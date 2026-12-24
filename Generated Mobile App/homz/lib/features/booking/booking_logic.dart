// What can happen to a booking. The screens call these functions.
// Kol elly momken ye7sal lel 7agz. El shashat betendah el functions di
import '../../core/data/app_data.dart';
import '../../core/data/database.dart';
import '../../core/data/models.dart';

// FR-11: the bookings of one user, as a customer or as a technician.
// 7ogozat el user, sawa2 howa customer aw technician
List<Booking> bookingsOf(AppUser user) {
  List<Booking> result = [];
  // Men el a5er lel awel, 3ashan el gedeed fo2
  for (int i = bookings.length - 1; i >= 0; i--) {
    final quotation = bookings[i].quotation;
    // || = aw: howa el technician aw howa el customer
    if (quotation.technician == user || quotation.request.customer == user) {
      result.add(bookings[i]);
    }
  }
  return result;
}

// The step after the current one, or null when the booking is finished.
// El 5atwa elly gaya, aw null law 5elsna
String? nextStatus(Booking booking) {
  // length - 1 3ashan a5er 5atwa malhash ba3daha
  for (int i = 0; i < bookingSteps.length - 1; i++) {
    // La2ena el 5atwa el 7aleya? Raga3 elly ba3daha
    if (bookingSteps[i] == booking.status) {
      return bookingSteps[i + 1];
    }
  }
  // Completed aw Cancelled: mafeesh ba3d keda
  return null;
}

// FR-10: the technician moves the booking to the next step.
// El technician byn2el el 7agz lel 5atwa elly ba3daha
void advanceBooking(Booking booking) {
  final String? next = nextStatus(booking);
  // Law fe 5atwa gaya bas
  if (next != null) {
    booking.status = next;
    saveBooking(booking);
    notifyBoth(booking, 'now $next.');
  }
}

// FR-12: only a booking that is still "Booked" can be cancelled.
// El customer byel8y, bas abl ma el technician yet7arrak
void cancelBooking(Booking booking) {
  // Law lessa Booked bas
  if (booking.status == 'Booked') {
    booking.status = 'Cancelled';
    saveBooking(booking);
    notifyBoth(booking, 'cancelled by the customer.');
  }
}

// FR-13: a simulated payment. A card ending in 0002 is declined and every
// other card is approved. The card number is never stored.
// Daf3 tagroba, mafeesh feloos 7a2i2eya. true = et2abal
bool payBooking(Booking booking, String card) {
  // $ = a5er el kalam. Card a5ro 0002 byetrefed, 3ashan nwarry el 7alteen
  if (RegExp(r'0002$').hasMatch(card.trim())) {
    return false;
  }
  // Et2abal: 3allem enno madfoo3
  booking.paid = true;
  saveBooking(booking);
  notifyBoth(booking, '${booking.quotation.price} EGP paid.');
  return true;
}

// FR-14: rate the technician from 1 to 5.
// Ne7faz el nogoom w el kalam
void reviewBooking(Booking booking, int rating, String review) {
  booking.rating = rating;
  booking.review = review;
  saveBooking(booking);
}

// FR-16: send a complaint to the administrator.
// Shakwa gedeeda, el admin hayshofha 3ando
void sendComplaint(Booking booking, String text) {
  final complaint = Complaint(booking, text);
  complaints.add(complaint);
  saveComplaint(complaint);
}
