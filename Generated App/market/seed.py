"""Demo data. The administrator's password is "admin", every other account's is "demo"."""
from datetime import timedelta

from django.contrib.auth.hashers import make_password
from django.utils import timezone

from .models import Booking, Category, ServiceRequest, User

# a one-pixel image standing in for an uploaded ID
FAKE_ID = ('data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9'
           'awAAAABJRU5ErkJggg==')


def seed():
    if User.objects.exists():
        return
    categories = {name: Category.objects.create(name=name, icon=icon) for name, icon in [
        ('Plumbing', '🚰'), ('Electrical', '💡'), ('Air Conditioning', '❄️'), ('Carpentry', '🪚'),
        ('Painting', '🎨'), ('Appliance Repair', '🧺')]}
    # a fixed salt gives every server the same hash, so a login survives a Vercel restart
    password = make_password('demo', salt='showcase')

    def user(username, first, last, role=User.CUSTOMER, **extra):
        return User.objects.create(username=username, first_name=first, last_name=last, role=role,
                                   password=password,
                                   email=f'{username}@example.com', **extra)

    def technician(username, first, last, category, approval='Approved'):
        return user(username, first, last, User.TECHNICIAN, category=categories[category], approval=approval,
                    id_document=FAKE_ID, phone='0100 000 0000')

    admin = user('admin', 'Site', 'Admin', User.ADMIN)
    admin.password = make_password('admin', salt='showcase')
    admin.save()
    sara = user('sara', 'Sara', 'Adel', phone='0101 234 5678', address='12 Abbas El Akkad, Nasr City')
    omar = technician('omar', 'Omar', 'Hassan', 'Plumbing')
    youssef = technician('youssef', 'Youssef', 'Nabil', 'Plumbing')
    mona = technician('mona', 'Mona', 'Samir', 'Electrical')
    karim = technician('karim', 'Karim', 'Fathy', 'Air Conditioning')
    technician('hany', 'Hany', 'Magdy', 'Carpentry', approval='Pending')

    today = timezone.localdate()

    def request(category, description, days):
        return ServiceRequest.objects.create(customer=sara, category=categories[category], description=description,
                                             address=sara.address, date=today + timedelta(days=days))

    for who, category, text, price, rating, review in [
        (omar, 'Plumbing', 'Replace the bathroom mixer tap', 350, 5, 'On time and very clean work.'),
        (youssef, 'Plumbing', 'Unclog the kitchen drain', 200, 4, 'Fixed quickly.'),
        (mona, 'Electrical', 'Install two ceiling lights', 450, 5, 'Neat wiring.'),
        (karim, 'Air Conditioning', 'Clean and recharge the AC', 600, 4, 'Cold again.'),
    ]:
        quotation = request(category, text, -14).quotations.create(technician=who, price=price)
        Booking.objects.create(quotation=quotation, status=Booking.COMPLETED, paid=True, rating=rating, review=review)

    item = request('Plumbing', 'Water is leaking under the kitchen sink and the cabinet is getting wet.', 2)
    item.quotations.create(technician=omar, price=300, note='I can come in the morning. Parts included.')
    item.quotations.create(technician=youssef, price=250, note='Available after 2 pm.')
    request('Electrical', 'The living room socket sparks when I plug anything in.', 3)
