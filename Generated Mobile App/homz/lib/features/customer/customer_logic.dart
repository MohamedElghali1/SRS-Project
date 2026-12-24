// What a customer can do with requests and quotations.
// Kol elly el customer ye2dar ye3melo. Mafeesh shakl hena, el 2awaneen bas
import '../../core/data/app_data.dart';
import '../../core/data/database.dart';
import '../../core/data/models.dart';

// The requests of a customer that do not have a booking yet.
// Talabat el customer elly lessa mat7agazetsh
List<ServiceRequest> openRequestsOf(AppUser customer) {
  List<ServiceRequest> result = [];
  // Neleff 3ala kol el talabat
  for (var request in requests) {
    // Bta3et el customer da, w lessa mafeehash 7agz
    if (request.customer == customer && request.booking == null) {
      result.add(request);
    }
  }
  return result;
}

// FR-05 and FR-06: save the request and tell the matching technicians.
// Bt7ot el talab w te2ool lel technicians
void postRequest(ServiceRequest request) {
  // Ne7faz el talab
  requests.add(request);
  saveNewRequest(request);
  // El technicians beto3 nafs el category bas
  for (var technician in approvedTechnicians(request.category)) {
    notify(
      technician,
      'New ${request.category.name} request: ${request.description}',
    );
  }
}

// FR-08: sort by the lowest price or by the highest rating.
// It compares every two quotations and swaps them when needed.
// Betratteb el as3ar 7asab el se3r aw el ta2yeem
List<Quotation> sortedQuotations(ServiceRequest request, String sortBy) {
  // Nesa5 el as3ar fe list tanya, 3ashan manla5batsh el asleya
  List<Quotation> list = [];
  for (var quotation in request.quotations) {
    // Law el admin wa22af el technician, se3ro mayezharsh
    if (quotation.technician.active) {
      list.add(quotation);
    }
  }
  // Loop gowa loop: ne2aren kol etneen b ba3d
  for (int i = 0; i < list.length; i++) {
    for (int j = i + 1; j < list.length; j++) {
      // El tany ar5as? Yeb2a nbaddelhom
      bool swap = list[j].price < list[i].price;
      // Law el tarteeb bel ta2yeem: el a3la yeb2a el awel
      if (sortBy == 'Rating') {
        swap = ratingOf(list[j].technician) > ratingOf(list[i].technician);
      }
      if (swap) {
        // temp = makan mo2akkat, 3ashan manday3sh el 2eema w e7na benbaddel
        final temp = list[i];
        list[i] = list[j];
        list[j] = temp;
      }
    }
  }
  return list;
}

// FR-09: accepting a quotation creates the booking.
// Lama el customer y2bal se3r. Di ahamm function 3and Ghali
Booking acceptQuotation(Quotation quotation) {
  // Raqam men el wa2t, 3ashan telephonen mayakhdoosh nafs el raqam
  final number = DateTime.now().millisecondsSinceEpoch % 1000000;
  final booking = Booking(number, quotation);
  // Ne7fazo
  bookings.add(booking);
  // Nerbot el talab bel 7agz, keda el talab ma2fool
  quotation.request.booking = booking;
  saveBooking(booking);
  // Ne2ool lel etneen
  notifyBoth(booking, 'created with the status Booked.');
  // Neraga3o 3ashan el shasha tefta7o
  return booking;
}

// FR-22: the leak sensor posts a plumbing request for the customer.
// It returns the message to show.
// Sensor el mayya. Mesh 7a2i2y, el card fel home hya elly betendah el function
// di
String reportLeak(AppUser customer) {
  // const = sabet mabyetghayarsh
  const String text = 'Leak detected by your leak sensor.';
  // Men gher 3enwan mesh hayenfa3 neb3at 7ad
  if (customer.address.isEmpty) {
    return 'Add your address in your profile first.';
  }
  // Fe talab men el sensor lessa maftoo7? Manekarrarsh
  for (var request in openRequestsOf(customer)) {
    if (request.description == text) {
      return 'Your leak sensor already posted a request.';
    }
  }
  // Ndawar 3ala category el sebaka
  for (var category in activeCategories()) {
    if (category.name == 'Plumbing') {
      // Nenazel el talab lewa7dena: enaharda (0) w men gher soora
      postRequest(
        ServiceRequest(customer, category, text, customer.address, 0, ''),
      );
      notify(customer, 'Your leak sensor posted a plumbing request.');
      return 'Your leak sensor posted a plumbing request.';
    }
  }
  // El admin shal el sebaka
  return 'There is no Plumbing category now.';
}
