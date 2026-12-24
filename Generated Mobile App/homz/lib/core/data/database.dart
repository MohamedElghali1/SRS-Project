// Firestore: the app data is saved here and shared between all phones.
// The lists in app_data.dart are a live copy of the database, so the screens
// keep reading the lists like before.
// El lists lessa mawgooda, bas dilwa2ty betetmely men Firestore
import 'dart:async';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:flutter/material.dart';
import 'app_data.dart';
import 'models.dart';

// Goes up every time the data changes. Screens listen to it.
final ValueNotifier<int> dataChanged = ValueNotifier(0);
// The last database error, shown to the user
final ValueNotifier<String> databaseError = ValueNotifier('');

// Put this on a State to redraw the screen when the data changes
mixin LiveData<T extends StatefulWidget> on State<T> {
  @override
  void initState() {
    super.initState();
    dataChanged.addListener(_redraw);
  }

  @override
  void dispose() {
    dataChanged.removeListener(_redraw);
    super.dispose();
  }

  void _redraw() => setState(() {});
}

typedef Docs = Map<String, Map<String, dynamic>>;

FirebaseFirestore get _db => FirebaseFirestore.instance;
final List<StreamSubscription> _subscriptions = [];
// Collection name -> document id -> fields, as Firestore sent them
final Map<String, Docs> _raw = {};
// One object per document, so the screens keep the same object after updates
final Map<String, AppUser> _users = {};
final Map<String, ServiceCategory> _categories = {};
final Map<String, ServiceRequest> _requests = {};
final Map<String, Quotation> _quotations = {};
final Map<String, Booking> _bookings = {};
final Map<String, Complaint> _complaints = {};
final Set<String> _waiting = {};
String _email = '';
bool _listening = false;
bool _seeded = false;
// false until the first answer from the server
bool databaseReady = false;

int _now() => DateTime.now().millisecondsSinceEpoch;

// ---------- reading ----------

// Start reading for the logged in user. Safe to call many times.
void startDatabase(String email) {
  if (email == _email) {
    return;
  }
  stopDatabase();
  _email = email;
  // First the profile of this user: it decides what else we may read
  _subscriptions.add(
    _db.collection('users').doc(email).snapshots(includeMetadataChanges: true)
        .listen((doc) {
      final data = doc.data();
      // Offline and nothing saved: we do not know yet if the profile exists
      if (data == null && doc.metadata.isFromCache) {
        return;
      }
      if (data == null) {
        databaseReady = true;
      } else {
        _raw.putIfAbsent('users', () => {})[email] = data;
        if (data['active'] == false) {
          // Suspended: stop the other readers, start them again if reactivated
          while (_subscriptions.length > 1) {
            _subscriptions.removeLast().cancel();
          }
          _waiting.clear();
          _listening = false;
          databaseReady = true;
        } else if (!_listening &&
            // A new profile: wait until the server has it
            !(databaseReady && doc.metadata.hasPendingWrites)) {
          _listenToAll(data['role']);
        }
      }
      _rebuild();
    }, onError: _onError),
  );
}

void _listenToAll(String role) {
  _listening = true;
  databaseReady = false;
  final bool isAdmin = role == 'Administrator';
  _listen('users', _db.collection('users'));
  _listen('categories', _db.collection('categories'));
  _listen('requests', _db.collection('requests'));
  _listen('bookings', _db.collection('bookings'));
  // Complaints and messages: only the admin sees everybody's
  Query<Map<String, dynamic>> complaintsQuery = _db.collection('complaints');
  if (!isAdmin) {
    complaintsQuery = complaintsQuery.where('customer', isEqualTo: _email);
  }
  _listen('complaints', complaintsQuery);
  _listen(
    'notifications',
    _db.collection('notifications').where('user', isEqualTo: _email),
  );
  // ID photos are private: the owner and the admin only
  Query<Map<String, dynamic>> idsQuery = _db.collection('ids');
  if (!isAdmin) {
    idsQuery = idsQuery.where('email', isEqualTo: _email);
  }
  _listen('ids', idsQuery);
}

void _listen(String name, Query<Map<String, dynamic>> query) {
  _waiting.add(name);
  _subscriptions.add(
    query.snapshots().listen((snapshot) {
      _raw[name] = {for (var doc in snapshot.docs) doc.id: doc.data()};
      _waiting.remove(name);
      if (_waiting.isEmpty) {
        databaseReady = true;
        // A new database is empty: the admin fills it with the demo data
        if (!_seeded &&
            currentUser?.role == 'Administrator' &&
            (_raw['categories']?.isEmpty ?? false) &&
            !snapshot.metadata.isFromCache) {
          _seeded = true;
          _seedDemoData();
        }
      }
      _rebuild();
    }, onError: _onError),
  );
}

void _onError(Object error) {
  // Errors during log out are expected
  if (FirebaseAuth.instance.currentUser != null) {
    databaseError.value = 'Database error: $error';
    dataChanged.value++;
  }
}

// Log out: stop reading and empty the lists
void stopDatabase() {
  for (var subscription in _subscriptions) {
    subscription.cancel();
  }
  _subscriptions.clear();
  _raw.clear();
  _waiting.clear();
  _users.clear();
  _categories.clear();
  _requests.clear();
  _quotations.clear();
  _bookings.clear();
  _complaints.clear();
  users = [];
  categories = [];
  requests = [];
  bookings = [];
  complaints = [];
  notifications = [];
  currentUser = null;
  _email = '';
  _listening = false;
  _seeded = false;
  databaseReady = false;
  databaseError.value = '';
}

// The documents of a collection, oldest first
List<MapEntry<String, Map<String, dynamic>>> _sorted(String name) {
  final list = (_raw[name] ?? {}).entries.toList();
  list.sort((a, b) => ((a.value['createdAt'] ?? 0) as int)
      .compareTo((b.value['createdAt'] ?? 0) as int));
  return list;
}

// Turn the documents into the objects and lists the screens use
void _rebuild() {
  categories = [];
  for (var entry in _sorted('categories')) {
    final data = entry.value;
    final category = _categories.putIfAbsent(
        entry.key, () => ServiceCategory(data['name'], data['icon']));
    category.id = entry.key;
    category.createdAt = data['createdAt'] ?? 0;
    category.name = data['name'];
    category.icon = data['icon'];
    category.active = data['active'];
    categories.add(category);
  }

  users = [];
  for (var entry in _sorted('users')) {
    final data = entry.value;
    final user = _users.putIfAbsent(
        entry.key, () => AppUser('', entry.key, data['role'], '', ''));
    user.createdAt = data['createdAt'] ?? 0;
    user.name = data['name'];
    user.role = data['role'];
    user.phone = data['phone'];
    user.address = data['address'];
    user.active = data['active'];
    user.approval = data['approval'];
    user.category = _categories[data['categoryId']];
    user.idPhoto = _raw['ids']?[entry.key]?['photo'] ??
        (data['hasId'] == true ? 'hidden' : '');
    users.add(user);
  }

  requests = [];
  for (var entry in _sorted('requests')) {
    final data = entry.value;
    final customer = _users[data['customer']];
    final category = _categories[data['categoryId']];
    if (customer == null || category == null) {
      continue;
    }
    final request = _requests.putIfAbsent(
        entry.key,
        () => ServiceRequest(customer, category, data['description'],
            data['address'], data['days'], data['photo']));
    request.id = entry.key;
    request.createdAt = data['createdAt'] ?? 0;
    request.booking = null;
    request.quotations = [];
    final Map<String, dynamic> offers = data['quotations'] ?? {};
    for (var offer in offers.entries) {
      final technician = _users[offer.key];
      if (technician == null) {
        continue;
      }
      final quotation = _quotations.putIfAbsent('${entry.key}|${offer.key}',
          () => Quotation(request, technician, 0, ''));
      quotation.price = offer.value['price'];
      quotation.note = offer.value['note'];
      request.quotations.add(quotation);
    }
    requests.add(request);
  }

  bookings = [];
  // A booking has the same id as its request
  for (var entry in _sorted('bookings')) {
    final data = entry.value;
    final request = _requests[entry.key];
    final technician = _users[data['technician']];
    if (request == null || technician == null) {
      continue;
    }
    final quotation = _quotations.putIfAbsent('${entry.key}|${technician.email}',
        () => Quotation(request, technician, data['price'], ''));
    final booking = _bookings.putIfAbsent(
        entry.key, () => Booking(data['number'], quotation));
    booking.createdAt = data['createdAt'] ?? 0;
    booking.status = data['status'];
    booking.paid = data['paid'];
    booking.rating = data['rating'];
    booking.review = data['review'];
    request.booking = booking;
    bookings.add(booking);
  }

  complaints = [];
  for (var entry in _sorted('complaints')) {
    final data = entry.value;
    final booking = _bookings[data['bookingId']];
    if (booking == null) {
      continue;
    }
    final complaint = _complaints.putIfAbsent(
        entry.key, () => Complaint(booking, data['text']));
    complaint.id = entry.key;
    complaint.createdAt = data['createdAt'] ?? 0;
    complaint.decision = data['decision'];
    complaints.add(complaint);
  }

  notifications = [];
  for (var entry in _sorted('notifications')) {
    final user = _users[entry.value['user']];
    if (user != null) {
      notifications.add(AppNotification(user, entry.value['text']));
    }
  }

  currentUser = _users[_email];
  dataChanged.value++;
}

// ---------- writing ----------

// We do not wait for the server: Firestore updates the app at once and sends
// the change when there is internet. A refused write shows a message.
void _write(Future<void> write) {
  write.catchError((Object error) {
    databaseError.value = 'Could not save: $error';
  });
}

// A new id for a document
String _newId(String collection) => _db.collection(collection).doc().id;

void saveUser(AppUser user) {
  if (user.createdAt == 0) {
    user.createdAt = _now();
  }
  _write(_db.collection('users').doc(user.email).set({
    'name': user.name,
    'role': user.role,
    'phone': user.phone,
    'address': user.address,
    'active': user.active,
    'approval': user.approval,
    'categoryId': user.category?.id,
    'hasId': user.idPhoto.isNotEmpty,
    'createdAt': user.createdAt,
  }));
}

void saveIdPhoto(AppUser technician) {
  _write(_db.collection('ids').doc(technician.email).set({
    'email': technician.email,
    'photo': technician.idPhoto,
  }));
}

void saveCategoryDocument(ServiceCategory category) {
  if (category.id.isEmpty) {
    category.id = _newId('categories');
    category.createdAt = _now();
    _categories[category.id] = category;
  }
  _write(_db.collection('categories').doc(category.id).set({
    'name': category.name,
    'icon': category.icon,
    'active': category.active,
    'createdAt': category.createdAt,
  }));
}

void saveNewRequest(ServiceRequest request) {
  request.id = _newId('requests');
  request.createdAt = _now();
  _requests[request.id] = request;
  _write(_db.collection('requests').doc(request.id).set({
    'customer': request.customer.email,
    'categoryId': request.category.id,
    'description': request.description,
    'address': request.address,
    'days': request.days,
    'photo': request.photo,
    'quotations': {
      for (var q in request.quotations)
        q.technician.email: {'price': q.price, 'note': q.note},
    },
    'createdAt': request.createdAt,
  }));
}

// Writes only the price of this technician, not the other prices
void saveQuotation(Quotation quotation) {
  final String email = quotation.technician.email;
  _quotations['${quotation.request.id}|$email'] = quotation;
  _write(_db.collection('requests').doc(quotation.request.id).update({
    FieldPath(['quotations', email]): {
      'price': quotation.price,
      'note': quotation.note,
    },
  }));
}

void saveBooking(Booking booking) {
  final request = booking.quotation.request;
  if (booking.createdAt == 0) {
    booking.createdAt = _now();
  }
  _bookings[request.id] = booking;
  _write(_db.collection('bookings').doc(request.id).set({
    'customer': request.customer.email,
    'technician': booking.quotation.technician.email,
    'price': booking.quotation.price,
    'number': booking.number,
    'status': booking.status,
    'paid': booking.paid,
    'rating': booking.rating,
    'review': booking.review,
    'createdAt': booking.createdAt,
  }));
}

void saveComplaint(Complaint complaint) {
  if (complaint.id.isEmpty) {
    complaint.id = _newId('complaints');
    complaint.createdAt = _now();
    _complaints[complaint.id] = complaint;
  }
  final quotation = complaint.booking.quotation;
  _write(_db.collection('complaints').doc(complaint.id).set({
    'bookingId': quotation.request.id,
    'customer': quotation.request.customer.email,
    'text': complaint.text,
    'decision': complaint.decision,
    'createdAt': complaint.createdAt,
  }));
}

void saveNotification(AppNotification notification) {
  _write(_db.collection('notifications').add({
    'user': notification.user.email,
    'text': notification.text,
    'createdAt': _now(),
  }));
}

// Copies the demo data of app_data.dart into an empty database
void _seedDemoData() {
  final admin = currentUser!;
  loadDemoData();
  final demoUsers = users;
  final demoRequests = requests;
  final demoBookings = bookings;
  for (var category in categories) {
    saveCategoryDocument(category);
  }
  for (var user in demoUsers) {
    _users[user.email] = user;
    saveUser(user);
    if (user.idPhoto.isNotEmpty) {
      saveIdPhoto(user);
    }
  }
  _users[admin.email] = admin;
  for (var request in demoRequests) {
    saveNewRequest(request);
  }
  for (var booking in demoBookings) {
    saveBooking(booking);
  }
}
