import base64
import json
from functools import wraps

from django import forms
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q, Sum
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from . import payments
from .models import Booking, Category, Complaint, Quotation, ServiceRequest, User

CU, TE, AD = User.CUSTOMER, User.TECHNICIAN, User.ADMIN
MAX_FILE = 2 * 1024 * 1024


def only(*roles):
    def decorate(view):
        @login_required
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            if request.user.role not in roles:  # e.g. a technician who followed a "Get started" button
                return redirect('dashboard')
            return view(request, *args, **kwargs)
        return wrapped
    return decorate


def data_url(upload):
    if not upload:
        return ''
    if upload.size > MAX_FILE or upload.content_type not in ('image/jpeg', 'image/png'):
        raise forms.ValidationError('Choose a JPEG or PNG image up to 2 MB.')
    return f'data:{upload.content_type};base64,{base64.b64encode(upload.read()).decode()}'


def notify(booking, text):  # FR-15
    for user in (booking.quotation.request.customer, booking.quotation.technician):
        user.notifications.create(text=f'Booking #{booking.pk}: {text}'[:300])


def send_to_technicians(item):  # FR-06
    for technician in User.objects.filter(role=TE, approval='Approved', category=item.category, is_active=True):
        technician.notifications.create(text=f'New {item.category} request: {item.description[:80]}')


# ---------------------------------------------------------------- accounts

class RegisterForm(UserCreationForm):
    role = forms.ChoiceField(choices=[(CU, 'Customer, I need a fix'), (TE, 'Technician, I want work')], label='I am a')

    class Meta:
        model = User
        fields = ['role', 'first_name', 'last_name', 'username', 'email', 'phone']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].required = True

    def clean_email(self):  # FR-01: one account per email address
        email = self.cleaned_data['email']
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('This email address already has an account.')
        return email


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'phone', 'address']


class RequestForm(forms.ModelForm):
    photo_file = forms.FileField(required=False, label='Photo (optional)')

    class Meta:
        model = ServiceRequest
        fields = ['category', 'description', 'address', 'date']
        widgets = {'date': forms.DateInput(attrs={'type': 'date'}),
                   'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'What needs fixing?'})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.filter(active=True)

    def clean_date(self):
        if self.cleaned_data['date'] < timezone.localdate():
            raise forms.ValidationError('Choose today or a later date.')
        return self.cleaned_data['date']

    def clean_photo_file(self):
        return data_url(self.cleaned_data['photo_file'])


def home(request):  # FR-04
    return render(request, 'home.html', {
        'categories': Category.objects.filter(active=True).annotate(available=Count(
            'technicians', filter=Q(technicians__approval='Approved', technicians__is_active=True))),
        'technicians': User.objects.filter(role=TE, approval='Approved', is_active=True)[:4],
    })


def register(request):  # FR-01
    form = RegisterForm(request.POST or None, initial={'role': request.GET.get('role', CU)})
    if form.is_valid():
        user = form.save(commit=False)
        user.role = form.cleaned_data['role']
        user.save()
        login(request, user)
        return redirect('dashboard')
    return render(request, 'form.html', {'title': 'Create your account', 'form': form, 'button': 'Sign up'})


# own views because Django's LoginView and LogoutView check a CSRF token even though the showcase has none
def sign_in(request):  # FR-02
    form = AuthenticationForm(request, request.POST or None)
    if form.is_valid():
        login(request, form.get_user())
        target = request.GET.get('next', '')
        return redirect(target if url_has_allowed_host_and_scheme(target, {request.get_host()}) else 'dashboard')
    return render(request, 'registration/login.html', {'form': form})


@require_POST
def sign_out(request):
    logout(request)
    return redirect('home')


@login_required
def profile(request):  # FR-03
    form = ProfileForm(request.POST or None, instance=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, 'Profile saved.')
        return redirect('profile')
    return render(request, 'form.html', {'title': 'Your profile', 'form': form, 'button': 'Save'})


@login_required
def notifications(request):
    return render(request, 'notifications.html', {'items': request.user.notifications.all()[:50]})


# ---------------------------------------------------------------- requests, quotations, bookings

@login_required
def dashboard(request):
    user = request.user
    if user.role == AD:
        return redirect('manage')
    if user.role == TE:
        jobs = ServiceRequest.objects.none()
        if user.approval == 'Approved':
            jobs = (ServiceRequest.objects.filter(category=user.category, customer__is_active=True)
                    .exclude(quotations__booking__isnull=False))
        return render(request, 'technician.html', {
            'jobs': jobs, 'bookings': Booking.objects.filter(quotation__technician=user),
            'categories': Category.objects.filter(active=True)})
    return render(request, 'customer.html', {
        'open_requests': user.requests.exclude(quotations__booking__isnull=False),
        'bookings': Booking.objects.filter(quotation__request__customer=user)})  # FR-11


@only(CU)
def new_request(request):  # FR-05
    form = RequestForm(request.POST or None, request.FILES or None,
                       initial={'address': request.user.address, 'category': request.GET.get('category'),
                                'date': timezone.localdate()})
    if form.is_valid():
        form.instance.customer = request.user
        form.instance.photo = form.cleaned_data['photo_file']
        item = form.save()
        send_to_technicians(item)
        messages.success(request, 'Request posted. Approved technicians were notified.')
        return redirect('request', item.pk)
    return render(request, 'form.html', {'title': 'Post a service request', 'form': form, 'button': 'Post request'})


@login_required
def request_page(request, pk):
    item = get_object_or_404(ServiceRequest, pk=pk)
    user = request.user
    technician = user.role == TE and user.approval == 'Approved' and user.category == item.category
    owner = item.customer == user
    if not (technician or owner):
        raise PermissionDenied
    if request.method == 'POST' and technician and not item.booking:  # FR-07
        price = request.POST.get('price', '')
        if price.isdecimal() and 0 < int(price) <= 1_000_000:
            Quotation.objects.update_or_create(request=item, technician=user, defaults={
                'price': int(price), 'note': request.POST.get('note', '')[:300]})
            item.customer.notifications.create(text=f'New quotation of {price} EGP from {user.name}.')
            messages.success(request, 'Quotation sent.')
        else:
            messages.error(request, 'Enter a price above zero.')
        return redirect('request', pk)
    sort = request.GET.get('sort', 'price')  # FR-08
    quotations = sorted(item.quotations.filter(technician__is_active=True),
                        key=lambda q: -(q.technician.rating or 0) if sort == 'rating' else q.price)
    return render(request, 'request.html', {
        'item': item, 'owner': owner, 'mine': item.quotations.filter(technician=user).first(),
        'quotations': quotations, 'sort': sort})


@only(CU)
@require_POST
def accept(request, pk):  # FR-09
    quotation = get_object_or_404(Quotation, pk=pk, request__customer=request.user, technician__is_active=True)
    booking = quotation.request.booking
    if not booking:
        booking = Booking.objects.create(quotation=quotation)
        notify(booking, 'created with the status Booked.')
        messages.success(request, 'Quotation accepted. Your booking is confirmed.')
    return redirect('booking', booking.pk)


@login_required
def booking_page(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    user = request.user
    customer = booking.quotation.request.customer == user
    technician = booking.quotation.technician == user
    if not (customer or technician):
        raise PermissionDenied
    if request.method == 'POST':
        action, text = request.POST.get('action'), request.POST.get('text', '').strip()[:500]
        done = booking.status == Booking.COMPLETED
        if action == 'advance' and technician and booking.next_status:  # FR-10
            booking.status = booking.next_status
            booking.save()
            notify(booking, f'now {booking.status}.')
        elif action == 'cancel' and customer and booking.status == Booking.BOOKED:  # FR-12
            booking.status = Booking.CANCELLED
            booking.save()
            notify(booking, 'cancelled by the customer.')
        elif action == 'pay' and customer and done and not booking.paid:  # FR-13
            if payments.charge(request.POST.get('card', ''), booking.quotation.price):
                booking.paid = True
                booking.save()
                notify(booking, f'{booking.quotation.price} EGP paid.')
                messages.success(request, 'Payment approved.')
            else:
                messages.error(request, 'The Payment Gateway declined the card. Try another one.')
        elif action == 'review' and customer and done and not booking.rating:  # FR-14
            if request.POST.get('rating') in list('12345'):
                booking.rating, booking.review = int(request.POST['rating']), text
                booking.save()
                messages.success(request, 'Thanks for your review.')
        elif action == 'complain' and customer and text:  # FR-16
            booking.complaints.create(text=text)
            messages.success(request, 'Complaint sent to the administrator.')
        return redirect('booking', pk)
    steps = Booking.STEPS
    reached = steps.index(booking.status) if booking.status in steps else -1
    return render(request, 'booking.html', {
        'booking': booking, 'customer': customer, 'technician': technician,
        'steps': [(name, i <= reached) for i, name in enumerate(steps)]})


# ---------------------------------------------------------------- technician approval and administration

@only(TE)
@require_POST
def upload_id(request):  # FR-17
    user = request.user
    try:
        document = data_url(request.FILES.get('document'))
    except forms.ValidationError as error:
        messages.error(request, error.messages[0])
        return redirect('dashboard')
    category = Category.objects.filter(pk=request.POST.get('category') or None, active=True).first()
    if document and category:
        user.id_document, user.category, user.approval = document, category, 'Pending'
        user.save()
        messages.success(request, 'ID uploaded. An administrator will check it.')
    else:
        messages.error(request, 'Choose your category and an ID image.')
    return redirect('dashboard')


@only(AD)
def manage(request):
    if request.method == 'POST':
        action, pk = request.POST.get('action'), request.POST.get('pk') or None
        if action in ('Approved', 'Rejected'):  # FR-18
            technician = get_object_or_404(User, pk=pk, role=TE)
            technician.approval = action
            technician.save()
            technician.notifications.create(text=f'Your technician account was {action.lower()}.')
        elif action == 'category':  # FR-19
            name = request.POST.get('name', '').strip()[:60]
            icon = request.POST.get('icon', '').strip()[:8] or '🔧'
            if not name or Category.objects.filter(name__iexact=name).exclude(pk=pk).exists():
                messages.error(request, 'Give the category a new name.')
            elif pk:
                Category.objects.filter(pk=pk).update(name=name, icon=icon)
            else:
                Category.objects.create(name=name, icon=icon)
        elif action == 'toggle_category':  # removed categories are hidden, old requests still point to them
            category = get_object_or_404(Category, pk=pk)
            category.active = not category.active
            category.save()
        elif action == 'toggle_user':  # FR-20: Django signs an inactive user out on their next click
            user = get_object_or_404(User.objects.exclude(role=AD), pk=pk)
            user.is_active = not user.is_active
            user.save()
        elif action == 'resolve':  # FR-21
            decision = request.POST.get('decision', '').strip()[:500]
            if decision:
                complaint = get_object_or_404(Complaint, pk=pk)
                complaint.decision = decision
                complaint.save()
                notify(complaint.booking, f'complaint resolved: {decision}')
        return redirect('manage')
    bookings = Booking.objects.all()
    return render(request, 'manage.html', {
        'stats': [
            ('Customers', User.objects.filter(role=CU).count()),
            ('Approved technicians', User.objects.filter(role=TE, approval='Approved').count()),
            ('Open requests', ServiceRequest.objects.exclude(quotations__booking__isnull=False).count()),
            ('Bookings', bookings.count()),
            ('Paid (EGP)', bookings.filter(paid=True).aggregate(total=Sum('quotation__price'))['total'] or 0),
            ('Open complaints', Complaint.objects.filter(decision='').count()),
        ],
        'recent': bookings[:5],
        'waiting': User.objects.filter(role=TE, approval='Pending').exclude(id_document=''),
        'complaints': Complaint.objects.order_by('decision', '-pk'),
        'categories': Category.objects.all(),
        'users': User.objects.exclude(role=AD).order_by('role', 'username'),
    })


def leak(request):  # FR-22
    """A device sends JSON {"username": ...}; the dashboard button posts as the signed-in customer."""
    if request.method != 'POST':
        return redirect('dashboard')
    from_device = request.content_type == 'application/json'
    if from_device:
        try:
            username = json.loads(request.body).get('username')
        except (ValueError, AttributeError):
            username = None
        user = User.objects.filter(username=username, role=CU, is_active=True).first()
    else:
        user = request.user if request.user.is_authenticated and request.user.role == CU else None
    category = Category.objects.filter(name='Plumbing', active=True).first()
    if not (user and category and user.address):
        if from_device:
            return JsonResponse({'error': 'unknown customer, no address or no Plumbing category'}, status=400)
        messages.error(request, 'Add your address in your profile first.')
        return redirect('profile')
    item = user.requests.filter(category=category, description__startswith='Leak detected') \
        .exclude(quotations__booking__isnull=False).first()
    if not item:
        item = user.requests.create(category=category, address=user.address, date=timezone.localdate(),
                                    description='Leak detected by your leak sensor.')
        send_to_technicians(item)
        user.notifications.create(text='Your leak sensor posted a plumbing request.')
    return JsonResponse({'request': item.pk}) if from_device else redirect('request', item.pk)
