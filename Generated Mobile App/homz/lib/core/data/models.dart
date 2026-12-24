// The classes of the app. Each class is a blueprint for one kind of object.
// El classes = el rasma beta3et kol 7aga fel app (user, talab, 7agz...)

// Class wa7da lel 3 anwa3: customer, technician, admin. El role howa elly
// byfarra2
class AppUser {
  // Firestore: document id and creation time
  int createdAt = 0;
  // El 7agat di 3and ay user
  String name;
  String email;
  String role; // Customer, Technician or Administrator
  String phone;
  String address;
  // true = el account sha8al, false = el admin wa22afo
  bool active = true; // false when the administrator suspends the account

  // Used by technicians only.
  // ? = momken null, 3ashan el customer malosh category
  ServiceCategory? category;
  // Fadya l7ad ma el technician yeb3at soret el beta2a
  String idPhoto = '';
  // Bybda2 Pending l7ad ma el admin yrod
  String approval = 'Pending'; // Pending, Approved or Rejected

  // Da el constructor: beh bne3mel user gedeed. this.name = 7ot el 2eema fel
  // name 3ala tool
  AppUser(this.name, this.email, this.role, this.phone, this.address);
}

// No3 el sho8l: sebaka, kahraba, takyeef...
class ServiceCategory {
  // Firestore: document id and creation time
  String id = '';
  int createdAt = 0;
  String name;
  // Emoji zay 🚰
  String icon;
  // Lama el admin yshelha bte2leb false, mesh benemsa7ha men el list
  bool active = true; // false when the administrator removes it

  // Constructor
  ServiceCategory(this.name, this.icon);
}

// El talab elly el customer byenazelo
class ServiceRequest {
  // Firestore: document id and creation time
  String id = '';
  int createdAt = 0;
  // Bn7ot el user kolo hena mesh esmo bas
  AppUser customer;
  ServiceCategory category;
  String description;
  String address;
  // Ba3d kam yom: 0 = enaharda, 1 = bokra
  int days; // days from today: 0 is today, 1 is tomorrow
  String photo;
  // Kol el as3ar elly gat 3al talab da, btebda2 fadya
  List<Quotation> quotations = [];
  // null = el talab lessa maftoo7, mafeesh 7ad et2abal
  Booking? booking; // null while the request is still open

  // Constructor: byta5od el bayanat bel tarteeb
  ServiceRequest(
    this.customer,
    this.category,
    this.description,
    this.address,
    this.days,
    this.photo,
  );

  // Bt7awel el raqam le kalam yetfehem
  String dayText() {
    // 0 yeb2a enaharda, 1 yeb2a bokra, 8er keda "in 3 days"
    if (days == 0) {
      return 'Today';
    } else if (days == 1) {
      return 'Tomorrow';
    } else {
      // $days = 7ot 2eemet el variable gowa el kalam
      return 'In $days days';
    }
  }
}

// 3ard el se3r elly el technician byeb3ato
class Quotation {
  // El se3r da le anhy talab
  ServiceRequest request;
  // Meen elly ba3ato
  AppUser technician;
  int price;
  // Mola7za, momken teb2a fadya
  String note;

  // Constructor
  Quotation(this.request, this.technician, this.price, this.note);
}

// El 7agz, byet3emel lama el customer y2bal se3r
class Booking {
  // Firestore: document id and creation time
  int createdAt = 0;
  int number;
  // Menha bnewsal lel technician w el talab w el customer
  Quotation quotation;
  // Kol 7agz byebda2 Booked
  String status = 'Booked';
  // Etdafa3 wala lessa
  bool paid = false;
  // null = el customer lessa ma2ayyemsh
  int? rating; // null until the customer rates the job
  // Kalam el customer 3an el sho8l
  String review = '';

  // Constructor
  Booking(this.number, this.quotation);
}

// Shakwa 3ala 7agz
class Complaint {
  // Firestore: document id and creation time
  String id = '';
  int createdAt = 0;
  Booking booking;
  String text;
  // Fadya = el admin lessa marradsh
  String decision = ''; // empty while the complaint is open

  // Constructor
  Complaint(this.booking, this.text);
}

// Resala wa7da le user wa7ed
class AppNotification {
  AppUser user;
  String text;

  // Constructor
  AppNotification(this.user, this.text);
}
