// FR-20: a suspended user can only log out.
// Law el admin wa22af el account, di el shasha el wa7eeda elly betezhar
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../../core/widgets/app_widgets.dart';

// StatelessWidget ya3ni el shasha di sabta, mafehash 7aga betetghayar
class SuspendedScreen extends StatelessWidget {
  const SuspendedScreen({super.key});

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    return AppPage(
      'Account suspended',
      subtitle: 'The administrator suspended this account.',
      picture: const SkyCircle('🔒', 84),
      bottomBar: const SizedBox(),
      [
        const SizedBox(height: 10),
        ElevatedButton(
          onPressed: () {
            // signOut = 5oroog. AuthGate haye7es lewa7do w yefta7 el welcome
            FirebaseAuth.instance.signOut();
          },
          child: const Text('Log out'),
        ),
      ],
    );
  }
}
