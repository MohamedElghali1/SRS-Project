// What a technician can do.
// Kol elly el technician ye2dar ye3melo
import '../../core/data/app_data.dart';
import '../../core/data/database.dart';
import '../../core/data/models.dart';

// Open requests in the category of the technician.
// El sho8l elly yenaseb el technician
List<ServiceRequest> jobsFor(AppUser technician) {
  List<ServiceRequest> result = [];
  // El gedeed el awel
  for (int i = requests.length - 1; i >= 0; i--) {
    final request = requests[i];
    // Nafs el category, lessa mat7agazsh, w el customer sha8al
    if (request.category == technician.category &&
        request.booking == null &&
        request.customer.active) {
      result.add(request);
    }
  }
  return result;
}

// The quotation this technician already sent, or null.
// Howa ba3at se3r 2abl keda 3al talab da?
Quotation? myQuotation(ServiceRequest request, AppUser technician) {
  for (var quotation in request.quotations) {
    if (quotation.technician == technician) {
      return quotation;
    }
  }
  // La2, lessa
  return null;
}

// FR-07: send a price. Sending again changes the first quotation.
// Teb3at se3r, w law ba3at 2abl keda bt3addelo
void sendQuotation(
  ServiceRequest request,
  AppUser technician,
  int price,
  String note,
) {
  final Quotation? old = myQuotation(request, technician);
  // Fe se3r 2adeem: ghayaro bas, mate3melsh wa7ed tany
  if (old != null) {
    old.price = price;
    old.note = note;
    saveQuotation(old);
  // Awel mara: se3r gedeed
  } else {
    final quotation = Quotation(request, technician, price, note);
    request.quotations.add(quotation);
    saveQuotation(quotation);
  }
  // Ne2ool lel customer
  notify(
    request.customer,
    'New quotation of $price EGP from ${technician.name}.',
  );
}

// FR-17: save the ID photo, then wait for the administrator.
// Ne7faz soret el beta2a
void uploadId(AppUser technician, ServiceCategory category, String photo) {
  technician.category = category;
  technician.idPhoto = photo;
  // Yerga3 Pending 3ashan el admin yshofha
  technician.approval = 'Pending';
  saveIdPhoto(technician);
  saveUser(technician);
}
