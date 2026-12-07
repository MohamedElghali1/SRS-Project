"""Class names follow the class diagram of the SRS. Payment and Review are fields of Booking."""
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import Avg


class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)
    icon = models.CharField(max_length=8, default='🔧')
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    CUSTOMER, TECHNICIAN, ADMIN = 'Customer', 'Technician', 'Administrator'

    role = models.CharField(max_length=13, default=CUSTOMER)
    phone = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=200, blank=True)
    # technicians only
    category = models.ForeignKey(Category, models.SET_NULL, null=True, blank=True, related_name='technicians')
    id_document = models.TextField(blank=True)  # data: URL, because Vercel has no disk for uploads
    approval = models.CharField(max_length=8, default='Pending')

    @property
    def name(self):
        return self.get_full_name() or self.username

    @property
    def rating(self):
        value = Booking.objects.filter(quotation__technician=self).aggregate(a=Avg('rating'))['a']
        return round(value, 1) if value else None

    @property
    def jobs_done(self):
        return Booking.objects.filter(quotation__technician=self, status=Booking.COMPLETED).count()


class ServiceRequest(models.Model):
    customer = models.ForeignKey(User, models.CASCADE, related_name='requests')
    category = models.ForeignKey(Category, models.PROTECT)
    description = models.TextField()
    address = models.CharField(max_length=200)
    date = models.DateField()
    photo = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-pk']

    @property
    def booking(self):
        return Booking.objects.filter(quotation__request=self).first()


class Quotation(models.Model):
    request = models.ForeignKey(ServiceRequest, models.CASCADE, related_name='quotations')
    technician = models.ForeignKey(User, models.CASCADE, related_name='quotations')
    price = models.PositiveIntegerField()
    note = models.CharField(max_length=300, blank=True)

    class Meta:
        unique_together = [('request', 'technician')]


class Booking(models.Model):
    BOOKED, COMPLETED, CANCELLED = 'Booked', 'Completed', 'Cancelled'
    STEPS = [BOOKED, 'On the Way', 'In Progress', COMPLETED]

    quotation = models.OneToOneField(Quotation, models.CASCADE, related_name='booking')
    status = models.CharField(max_length=12, default=BOOKED)
    paid = models.BooleanField(default=False)
    rating = models.PositiveSmallIntegerField(null=True, blank=True)
    review = models.CharField(max_length=500, blank=True)

    class Meta:
        ordering = ['-pk']

    @property
    def next_status(self):
        if self.status in self.STEPS[:-1]:
            return self.STEPS[self.STEPS.index(self.status) + 1]


class Complaint(models.Model):
    booking = models.ForeignKey(Booking, models.CASCADE, related_name='complaints')
    text = models.TextField()
    decision = models.CharField(max_length=500, blank=True)  # empty while open


class Notification(models.Model):
    user = models.ForeignKey(User, models.CASCADE, related_name='notifications')
    text = models.CharField(max_length=300)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-pk']
