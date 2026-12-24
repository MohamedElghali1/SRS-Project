// What the administrator can do.
// Kol elly el admin ye2dar ye3melo
import '../../core/data/app_data.dart';
import '../../core/data/database.dart';
import '../../core/data/models.dart';

// The numbers on the dashboard: label -> value.
// Betraga3 Map: el esm w el raqam beta3o
Map<String, int> dashboardStats() {
  // Ne3ed el customers
  int customers = 0;
  for (var user in users) {
    if (user.role == 'Customer') {
      customers++;
    }
  }
  // El talabat elly lessa mat7agazetsh
  int openRequests = 0;
  for (var request in requests) {
    if (request.booking == null) {
      openRequests++;
    }
  }
  // Magmoo3 el feloos elly etdafa3et
  int paid = 0;
  for (var booking in bookings) {
    if (booking.paid) {
      // Nzawwed se3r kol 7agz madfoo3
      paid = paid + booking.quotation.price;
    }
  }
  // El shakawy elly lessa mafeesh 3aleha rad
  int openComplaints = 0;
  for (var complaint in complaints) {
    if (complaint.decision.isEmpty) {
      openComplaints++;
    }
  }
  // {} = Map gdeeda, esm : raqam
  return {
    'Customers': customers,
    'Technicians': approvedTechnicians(null).length,
    'Open requests': openRequests,
    'Bookings': bookings.length,
    'Paid (EGP)': paid,
    'Open complaints': openComplaints,
  };
}

// Technicians who sent an ID and wait for an answer.
// El technicians elly ba3ato beta2a w mestaneyeen
List<AppUser> waitingTechnicians() {
  List<AppUser> result = [];
  for (var user in users) {
    // Technician, w Pending, w ba3at soora fe3lan
    if (user.role == 'Technician' &&
        user.approval == 'Pending' &&
        user.idPhoto.isNotEmpty) {
      result.add(user);
    }
  }
  return result;
}

// FR-18: answer is "Approved" or "Rejected".
// El admin 2al Approved aw Rejected
void answerTechnician(AppUser technician, String answer) {
  // Ne7faz el rad
  technician.approval = answer;
  saveUser(technician);
  // Ne2ool lel technician
  notify(technician, 'Your technician account: $answer.');
}

// FR-19: add a category, or change the old one. False if the name is used.
// Tzawwed category aw t3addel wa7da. false = el esm mawgood
bool saveCategory(ServiceCategory? old, String name, String icon) {
  for (var category in categories) {
    // toLowerCase() 3ashan Plumbing w plumbing yeb2o nafs el esm
    if (category != old &&
        category.name.toLowerCase() == name.toLowerCase()) {
      return false;
    }
  }
  // null = gedeeda
  if (old == null) {
    final category = ServiceCategory(name, icon);
    categories.add(category);
    saveCategoryDocument(category);
  // Mesh null = ta3deel lel 2adeema
  } else {
    old.name = name;
    old.icon = icon;
    saveCategoryDocument(old);
  }
  return true;
}

// FR-21: write the decision and tell both sides.
// El admin katab 2araro
void resolveComplaint(Complaint complaint, String decision) {
  // Lama teb2a mesh fadya, el shakwa teb2a Resolved
  complaint.decision = decision;
  saveComplaint(complaint);
  // Ne2ool lel customer w el technician
  notifyBoth(complaint.booking, 'complaint resolved: $decision');
}
