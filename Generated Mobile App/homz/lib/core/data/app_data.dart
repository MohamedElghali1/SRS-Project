// All the data of the app, stored in lists. The lists start again with the
// demo data every time the app starts.
// Da el "database" beta3etna: lists 3adeya. Lama el app ye2fel kol 7aga btergaa
// zay el awel
import 'models.dart';

// Kol list feeha no3 wa7ed men el objects. [] = btebda2 fadya
List<AppUser> users = [];
List<ServiceCategory> categories = [];
List<ServiceRequest> requests = [];
List<Booking> bookings = [];
List<Complaint> complaints = [];
List<AppNotification> notifications = [];

// Meen elly da5el dilwa2ty
AppUser? currentUser; // the user who is logged in, set by AuthGate

// The steps of a booking, in order.
// El tarteeb mohem 3ashan nextStatus() bta5od elly ba3do
const List<String> bookingSteps = [
  'Booked',
  'On the Way',
  'In Progress',
  'Completed',
];

// Demo accounts for the login screen: email -> password.
// Map = mofta7 w 2eema. Hena el email howa el mofta7 w el password hya el 2eema
const Map<String, String> demoAccounts = {
  'sara@example.com': 'demo1234',
  'omar@example.com': 'demo1234',
  'admin@example.com': 'admin1234',
};

// ---------- small helpers used by many screens ----------

// Bendawar 3ala user bel email
AppUser? findUser(String email) {
  // Neleff 3ala kol el users wa7ed wa7ed
  for (var user in users) {
    if (user.email == email) {
      // La2enah, nraga3o w n5rog 3ala tool
      return user;
    }
  }
  // Laffena 3al kol w mala2enahosh
  return null;
}

// Bte3mel resala gedeeda le user mo3ayan
void notify(AppUser user, String text) {
  // add = zawwed fe a5er el list
  notifications.add(AppNotification(user, text));
}

// FR-15: tell the customer and the technician that a booking changed.
// Nafs el resala lel customer w el technician sawa
void notifyBoth(Booking booking, String text) {
  // Bn3mel el kalam mara wa7da
  final String message = 'Booking #${booking.number}: $text';
  // Newsal lel customer: 7agz -> se3r -> talab -> customer
  notify(booking.quotation.request.customer, message);
  // W de lel technician
  notify(booking.quotation.technician, message);
}

// El categories elly el admin mashalhash
List<ServiceCategory> activeCategories() {
  // El tare2a elly bnesta3melha fel app kolo: list fadya, neleff, neshoof el
  // shart, nzawwed
  List<ServiceCategory> result = [];
  for (var category in categories) {
    // Law sha8ala bas zawwedha
    if (category.active) {
      result.add(category);
    }
  }
  return result;
}

// Approved technicians. Pass a category to get only its technicians.
// El technicians el ma2booleen. Law ba3atna null ygeeb kol el categories
List<AppUser> approvedTechnicians(ServiceCategory? category) {
  List<AppUser> result = [];
  for (var user in users) {
    // && = lazem el talat shoroot yeb2o sa7
    if (user.role == 'Technician' && user.approval == 'Approved' && user.active) {
      // || = aw. Ya mafeesh category mo3ayana, ya howa men nafs el category
      if (category == null || user.category == category) {
        result.add(user);
      }
    }
  }
  return result;
}

// Average of all the ratings of a technician. 0 means no rating yet.
// Motawaset ta2yeem el technician (magmoo3 / 3adad)
double ratingOf(AppUser technician) {
  // total = magmoo3 el nogoom, count = kam wa7ed 2ayyem
  int total = 0;
  int count = 0;
  for (var booking in bookings) {
    // Momken null law el customer lessa ma2ayyemsh
    final int? rating = booking.rating;
    // Bne7seb bas 7agz el technician da w elly leeh ta2yeem
    if (booking.quotation.technician == technician && rating != null) {
      total = total + rating;
      // ++ = zawwed wa7ed
      count++;
    }
  }
  // Law mafeesh ta2yeem raga3 0, 3ashan man2esemsh 3ala sefr
  if (count == 0) {
    return 0;
  }
  // El motawaset
  return total / count;
}

// El kalam elly byezhar ta7t esm el technician
String ratingText(AppUser technician) {
  // Ne3ed kam sho8lana 5allasha
  int jobs = 0;
  for (var booking in bookings) {
    // Bta3to w kamana Completed
    if (booking.quotation.technician == technician &&
        booking.status == 'Completed') {
      jobs++;
    }
  }
  final double rating = ratingOf(technician);
  // Lessa gedeed w malosh ta2yeem
  if (rating == 0) {
    return 'New · jobs: $jobs';
  }
  // toStringAsFixed(1) = raqam wa7ed ba3d el 3alama, zay 4.5
  return '★ ${rating.toStringAsFixed(1)} · jobs: $jobs';
}

// ---------- demo data ----------

// Bayanat el tagroba, 3ashan el app mayeb2ash fady lama nefta7o
void loadDemoData() {
  // 6 categories, kol wa7da esm w emoji
  final plumbing = ServiceCategory('Plumbing', '🚰');
  final electrical = ServiceCategory('Electrical', '💡');
  final cooling = ServiceCategory('Air Conditioning', '❄️');
  final carpentry = ServiceCategory('Carpentry', '🪚');
  final painting = ServiceCategory('Painting', '🎨');
  final appliances = ServiceCategory('Appliance Repair', '🧺');
  // N7ottohom fel list
  categories = [
    plumbing,
    electrical,
    cooling,
    carpentry,
    painting,
    appliances,
  ];

  // El customer beta3 el demo
  final sara = AppUser('Sara Adel', 'sara@example.com', 'Customer',
      '0101 234 5678', '12 Abbas El Akkad, Nasr City');
  // El admin beta3 el demo
  final admin = AppUser('Site Admin', 'admin@example.com', 'Administrator',
      '', '');
  // Nebda2 el list b Sara w el admin
  users = [sara, admin];

  // 5 technicians. El function bte3melhom w tzawwedhom fel list
  final omar = addDemoTechnician('Omar Hassan', 'omar', plumbing);
  final youssef = addDemoTechnician('Youssef Nabil', 'youssef', plumbing);
  final mona = addDemoTechnician('Mona Samir', 'mona', electrical);
  final karim = addDemoTechnician('Karim Fathy', 'karim', cooling);
  final hany = addDemoTechnician('Hany Magdy', 'hany', carpentry);
  // Hany lessa mestanny, 3ashan el admin yla2y 7ad y2balo
  hany.approval = 'Pending';

  // 4 7ogozat 2adema metkhallasa, 3ashan yeb2a fe ta2yeemat
  addDemoBooking(sara, omar, 'Replace the bathroom mixer tap', 350, 5,
      'On time and very clean work.');
  addDemoBooking(
      sara, youssef, 'Unclog the kitchen drain', 200, 4, 'Fixed quickly.');
  addDemoBooking(
      sara, mona, 'Install two ceiling lights', 450, 5, 'Neat wiring.');
  addDemoBooking(
      sara, karim, 'Clean and recharge the AC', 600, 4, 'Cold again.');

  // Talab maftoo7 w 3aleh se3reen, 3ashan negarrab el mo2arna 3ala tool
  final leak = ServiceRequest(
      sara,
      plumbing,
      'Water is leaking under the kitchen sink and the cabinet is getting wet.',
      sara.address,
      2,
      'assets/images/sample_leak.png');
  // Se3r Omar: 300
  leak.quotations.add(Quotation(
      leak, omar, 300, 'I can come in the morning. Parts included.'));
  // W se3r Youssef: 250
  leak.quotations.add(Quotation(leak, youssef, 250, 'Available after 2 pm.'));
  // N7ot el talab fel list
  requests.add(leak);
  // Talab tany kahraba, lessa mafeesh 3aleh as3ar
  requests.add(ServiceRequest(
      sara,
      electrical,
      'The living room socket sparks when I plug anything in.',
      sara.address,
      3,
      ''));
}

// Function bte3mel technician gahez, badal ma nkarrar nafs el kalam 5 marrat
AppUser addDemoTechnician(
    String name, String username, ServiceCategory category) {
  final user = AppUser(
      name, '$username@example.com', 'Technician', '0100 000 0000', '');
  // El 7agat di mesh fel constructor fa bn7ottaha ba3deeha
  user.category = category;
  user.idPhoto = 'assets/images/sample_id.png';
  user.approval = 'Approved';
  // Zawwedo w raga3o
  users.add(user);
  return user;
}

// Bte3mel 7agz kamel: talab, se3r, daf3, w ta2yeem
void addDemoBooking(AppUser customer, AppUser technician, String description,
    int price, int rating, String review) {
  // 1. El talab. category! = e7na mota2akedeen ennaha mesh null
  final request = ServiceRequest(customer, technician.category!, description,
      customer.address, 0, '');
  // 2. El se3r
  final quotation = Quotation(request, technician, price, '');
  request.quotations.add(quotation);
  // 3. El 7agz, raqamo = 3adad el 7ogozat + 1
  final booking = Booking(bookings.length + 1, quotation);
  // 4. Ne5alleeh metkhallas w madfoo3 w leeh ta2yeem
  booking.status = 'Completed';
  booking.paid = true;
  booking.rating = rating;
  booking.review = review;
  // Nerbot el talab bel 7agz
  request.booking = booking;
  requests.add(request);
  bookings.add(booking);
}
