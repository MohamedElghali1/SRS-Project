// The user opens the link in the email, then taps "i verified my email".
// El user yefta7 el link elly geh 3al email, ba3dein yerga3 ydoos hena
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../../core/widgets/app_widgets.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class VerifyEmailScreen extends StatefulWidget {
  // Function gaya men AuthGate
  final Function() onDone;

  const VerifyEmailScreen(this.onDone, {super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<VerifyEmailScreen> createState() => _VerifyEmailScreenState();
}

// El sho8l beta3 el shasha
class _VerifyEmailScreenState extends State<VerifyEmailScreen> {
  // El kalam elly byezhar, w byetghayar
  String message = 'Open the link we sent you, then come back here.';

  // Betshoof howa akked el email wala lessa
  Future<void> checkVerified() async {
    // reload() gets the fresh user from the Firebase server.
    // Mohem: men gher reload() el app hayefdal fakro mesh met2akked
    await FirebaseAuth.instance.currentUser?.reload();
    // El shasha et2afalet? 5alas
    if (!mounted) {
      return; // the user already left this screen
    }
    // El user ba3d el ta7dees
    final refreshedUser = FirebaseAuth.instance.currentUser;
    // ?? false = law null e3tebro la2
    if (refreshedUser?.emailVerified ?? false) {
      // Tamam! 5ally AuthGate yekammel
      widget.onDone();
    } else {
      // Lessa, ghayar el kalam
      setState(() {
        message = 'Not verified yet. Open the link in your inbox first.';
      });
    }
  }

  // Teb3at el link tany
  Future<void> sendAgain() async {
    // El kalam law kol 7aga meshyet kwayes
    String result = 'We sent the link again. Check your spam folder too.';
    try {
      await FirebaseAuth.instance.currentUser?.sendEmailVerification();
    // Firebase momken yrfod law ba3atna keteer
    } on FirebaseAuthException catch (e) {
      result = e.message ?? 'Could not send the email. Try again later.';
    }
    // Lazem el shasha teb2a maftoo7a abl setState
    if (mounted) {
      setState(() {
        message = result;
      });
    }
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    // El email elly ba3atna 3aleh
    final String email = FirebaseAuth.instance.currentUser?.email ?? '';
    return AppPage(
      'Check your email',
      subtitle: 'We sent a link to $email',
      step: 2,
      // bottomBar fadya = mafeesh zorar rogoo3
      bottomBar: const SizedBox(),
      [
        // Soret el zarf
        Image.asset('assets/images/mail.png', height: 240),
        const SizedBox(height: 12),
        // El kalam elly byetghayar
        Text(message, textAlign: TextAlign.center),
        const SizedBox(height: 24),
        // "Ana akkedt el email"
        ElevatedButton(
          onPressed: checkVerified,
          child: const Text('I verified my email'),
        ),
        const SizedBox(height: 12),
        // Eb3at el link tany
        OutlinedButton(
          onPressed: sendAgain,
          child: const Text('Send the link again'),
        ),
        const SizedBox(height: 6),
        // 5oroog
        TextButton(
          onPressed: () {
            FirebaseAuth.instance.signOut();
          },
          child: const Text('Log out'),
        ),
      ],
    );
  }
}
