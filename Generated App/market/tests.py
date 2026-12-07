from django.test import Client, TestCase
from django.utils import timezone

from .models import Booking, Category, Complaint, ServiceRequest, User
from .seed import seed


class Flow(TestCase):
    def setUp(self):
        seed()

    def as_user(self, name):
        self.assertTrue(self.client.login(username=name, password='admin' if name == 'admin' else 'demo'))

    def test_request_to_review(self):
        self.as_user('sara')
        self.client.post('/request/new/', {'category': Category.objects.get(name='Plumbing').pk,
                                           'description': 'Broken tap', 'address': 'x', 'date': timezone.localdate()})
        item = ServiceRequest.objects.first()
        self.as_user('omar')
        self.client.post(f'/request/{item.pk}/', {'price': '100'})
        self.as_user('sara')
        self.client.post(f'/quotation/{item.quotations.get().pk}/accept/')
        booking = Booking.objects.first()
        url = f'/booking/{booking.pk}/'
        self.client.post(url, {'action': 'pay', 'card': '4242'})  # too early
        self.as_user('omar')
        for _ in range(3):
            self.client.post(url, {'action': 'advance'})
        self.as_user('sara')
        self.client.post(url, {'action': 'cancel'})  # too late
        booking.refresh_from_db()
        self.assertEqual((booking.status, booking.paid), ('Completed', False))
        self.client.post(url, {'action': 'pay', 'card': '4000 0000 0000 0002'})
        booking.refresh_from_db()
        self.assertFalse(booking.paid)
        self.client.post(url, {'action': 'pay', 'card': '4242 4242 4242 4242'})
        self.client.post(url, {'action': 'review', 'rating': '5', 'text': 'Great'})
        self.client.post(url, {'action': 'complain', 'text': 'Left a mess'})
        booking.refresh_from_db()
        self.assertEqual((booking.paid, booking.rating), (True, 5))
        self.as_user('admin')
        complaint = Complaint.objects.get()
        self.client.post('/manage/', {'action': 'resolve', 'pk': complaint.pk, 'decision': 'Refund 20 EGP'})
        self.client.post('/manage/', {'action': 'toggle_user', 'pk': booking.quotation.technician.pk})
        self.assertFalse(self.client.login(username='omar', password='demo'))

    def test_login_and_logout_like_a_browser(self):
        client = Client(enforce_csrf_checks=True)  # the default test client skips the check that broke logout
        client.get('/login/')
        reply = client.post('/login/', {'username': 'sara', 'password': 'demo'})
        self.assertRedirects(reply, '/dashboard/')
        client.get('/dashboard/')
        self.assertRedirects(client.post('/logout/'), '/')
        self.assertEqual(client.get('/dashboard/').status_code, 302)  # signed out

    def test_leak_and_pages(self):
        for _ in range(2):  # the second report does not post a duplicate
            reply = self.client.post('/leak/', {'username': 'sara'}, content_type='application/json')
        self.assertEqual(ServiceRequest.objects.filter(description__startswith='Leak').count(), 1)
        booking = Booking.objects.first()
        pages = {'sara': ['/dashboard/', '/profile/', '/notifications/', '/request/new/',
                          f"/request/{reply.json()['request']}/", f'/booking/{booking.pk}/'],
                 'omar': ['/dashboard/'], 'hany': ['/dashboard/'], 'admin': ['/manage/']}
        for name, urls in pages.items():
            self.as_user(name)
            for url in ['/', *urls]:
                self.assertEqual(self.client.get(url).status_code, 200, f'{name} {url}')
        stats = dict(self.client.get('/manage/').context['stats'])
        self.assertEqual((stats['Bookings'], stats['Paid (EGP)'], stats['Open complaints']), (4, 1600, 0))
        self.client.logout()
        for url in ['/', '/login/', '/register/']:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_register_and_approval(self):
        form = {'role': User.TECHNICIAN, 'username': 'new', 'email': 'SARA@example.com',
                'password1': 'Zx9!pass-demo', 'password2': 'Zx9!pass-demo'}
        self.client.post('/register/', form)
        self.assertFalse(User.objects.filter(username='new').exists())  # the email is taken
        self.client.post('/register/', {**form, 'email': 'new@example.com'})
        new = User.objects.get(username='new')
        self.assertEqual(new.role, User.TECHNICIAN)
        self.as_user('admin')
        self.client.post('/manage/', {'action': 'Approved', 'pk': new.pk})
        self.client.post('/manage/', {'action': 'category', 'pk': '', 'name': 'Gardening', 'icon': ''})
        new.refresh_from_db()
        self.assertEqual(new.approval, 'Approved')
        self.assertTrue(Category.objects.filter(name='Gardening').exists())
