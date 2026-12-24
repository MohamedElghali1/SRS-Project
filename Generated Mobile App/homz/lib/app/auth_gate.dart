// Decides which screen the user sees. It listens to Firebase, so login and
// logout change the screen automatically.
// Da bawab el app: byshoof meen da5el w yeftahlo el shasha beta3to
import 'package:firebase_auth/firebase_auth.dart';
import '../core/data/database.dart';
import 'package:flutter/material.dart';
import '../core/data/app_data.dart';
import '../core/data/models.dart';
import '../features/admin/admin_home_screen.dart';
import '../features/auth/setup_profile_screen.dart';
import '../features/auth/suspended_screen.dart';
import '../features/auth/verify_email_screen.dart';
import '../features/auth/welcome_screen.dart';
import '../features/customer/customer_home_screen.dart';
import '../features/technician/technician_home_screen.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class AuthGate extends StatefulWidget {
  const AuthGate({super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<AuthGate> createState() => _AuthGateState();
}

// Hena el sho8l el 7a2i2i beta3 el bawab
class _AuthGateState extends State<AuthGate> with LiveData {
  // The verify and setup screens call this when they finish.
  // Shashet el verify w el setup byendaho di lama ye5allaso
  void refresh() {
    // setState fadya = ersem el shasha tany bas
    setState(() {});
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    // StreamBuilder byesma3 le Firebase 3al tool, ay login aw logout byersem
    // tany
    return StreamBuilder<User?>(
      // Da el "radio" elly bye2ol meen da5el dilwa2ty
      stream: FirebaseAuth.instance.authStateChanges(),
      // snapshot = a5er 5abar geh men Firebase
      builder: (context, snapshot) {
        // Lessa mestaneyeen Firebase? Warreehom dayra betlef
        if (snapshot.connectionState == ConnectionState.waiting) {
          return const Scaffold(
            body: Center(child: CircularProgressIndicator()),
          );
        }

        // El user elly 3amel login. ? ya3ni momken yeb2a null (mafeesh 7ad)
        final User? user = FirebaseAuth.instance.currentUser;
        // Mafeesh 7ad da5el? Yeb2a shashet el welcome
        if (user == null) {
          stopDatabase();
          return const WelcomeScreen();
        }

        // Ebda2 2ra2et el bayanat men Firestore
        startDatabase(user.email ?? '');
        if (!databaseReady) {
          return Scaffold(
            body: Center(
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  const CircularProgressIndicator(),
                  const SizedBox(height: 16),
                  if (databaseError.value.isNotEmpty)
                    Text(databaseError.value, textAlign: TextAlign.center),
                  TextButton(
                    onPressed: () => FirebaseAuth.instance.signOut(),
                    child: const Text('Log out'),
                  ),
                ],
              ),
            ),
          );
        }

        // Firebase Auth knows the email. The database knows the role.
        // Auth ye3raf el email bas, el role fel database
        final AppUser? profile = findUser(user.email ?? '');
        // Ne7fazo hena 3ashan kol el shashat te3raf meen elly da5el
        currentUser = profile;

        // Mafeesh profile? Yeb2a da 7ad gedeed
        if (profile == null) {
          // ! ya3ni "mesh". Lessa ma2akkedsh el email? Yeroo7 shashet el verify
          if (!user.emailVerified) {
            return VerifyEmailScreen(refresh);
          }
          // 2akked el email bas lessa ma3amalsh profile
          return SetupProfileScreen(refresh);
        }
        // El admin wa22af el account? Yshoof shashet el suspended bas
        if (!profile.active) {
          return const SuspendedScreen();
        }
        // Hena ben5tar el home 7asab el role: Customer aw Technician aw Admin
        if (profile.role == 'Customer') {
          return const CustomerHomeScreen();
        } else if (profile.role == 'Technician') {
          return const TechnicianHomeScreen();
        } else {
          return const AdminHomeScreen();
        }
      },
    );
  }
}
