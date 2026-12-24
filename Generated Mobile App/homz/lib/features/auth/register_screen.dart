// FR-01: create an account. Firebase allows one account per email.
// Shashet 3amal account gedeed. Kol email leeh account wa7ed bas
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../../core/data/validators.dart';
import '../../core/widgets/app_widgets.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class RegisterScreen extends StatefulWidget {
  const RegisterScreen({super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<RegisterScreen> createState() => _RegisterScreenState();
}

// El sho8l beta3 el shasha
class _RegisterScreenState extends State<RegisterScreen> {
  // Da mofta7 el form, beh bne3raf law kol el 5anat maktooba sa7
  final _formKey = GlobalKey<FormState>();
  // Controller le kol 5ana
  final emailController = TextEditingController();
  final passwordController = TextEditingController();
  final confirmController = TextEditingController();
  // true = mestaneyeen Firebase
  bool isLoading = false;

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    emailController.dispose();
    passwordController.dispose();
    confirmController.dispose();
    super.dispose();
  }

  // Btetnafez lama ndoos sign up
  Future<void> register() async {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_formKey.currentState!.validate()) {
      return;
    }
    // Ne2fel el zorar l7ad ma Firebase yrod
    setState(() {
      isLoading = true;
    });
    try {
      // Firebase bye3mel el account w yda5al el user 3ala tool
      final credential = await FirebaseAuth.instance
          .createUserWithEmailAndPassword(
            email: emailController.text.trim(),
            password: passwordController.text,
          );
      // Neb3at link lel email. ?. ya3ni law user mesh null
      await credential.user?.sendEmailVerification();
      // mounted = el shasha lessa maftoo7a. Net2akked 3ashan e7na estannena
      if (mounted) {
        Navigator.pop(context); // back to AuthGate, which shows verify email
      }
    // Law Firebase rafad
    } on FirebaseAuthException catch (e) {
      showError(e);
    }
  }

  // Btwarry sabab el rafd
  void showError(FirebaseAuthException e) {
    // El shasha et2afalet? Mate3melsh 7aga
    if (!mounted) {
      return; // the user already left this screen
    }
    setState(() {
      // Neraga3 el zorar
      isLoading = false;
    });
    // Password da3eef
    if (e.code == 'weak-password') {
      showMessage(context, 'The password provided is too weak.');
    // El email da leeh account 2abl keda
    } else if (e.code == 'email-already-in-use') {
      showMessage(context, 'An account already exists for that email.');
    } else {
      showMessage(context, e.message ?? 'Sign up failed. Try again.');
    }
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    return AppPage('Get started', subtitle: 'Create your HOMZ account', step: 1, [
      // Kol el 5anat fe form wa7ed
      Form(
        key: _formKey,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // El email
            TextFormField(
              controller: emailController,
              keyboardType: TextInputType.emailAddress,
              decoration: const InputDecoration(labelText: 'Email'),
              validator: checkEmail,
            ),
            const SizedBox(height: 16),
            // El password
            TextFormField(
              controller: passwordController,
              obscureText: true,
              decoration: const InputDecoration(
                labelText: 'Password, 6 characters or more',
              ),
              validator: checkPassword,
            ),
            const SizedBox(height: 16),
            // Nafs el password tany lel ta2keed
            TextFormField(
              controller: confirmController,
              obscureText: true,
              decoration: const InputDecoration(labelText: 'Confirm password'),
              // Validator maktoob hena 3ashan lazem ne2arno bel password
              validator: (value) {
                // != ya3ni mesh zay ba3d
                if (value != passwordController.text) {
                  return 'The passwords are not the same';
                }
                // null = tamam
                return null;
              },
            ),
            const SizedBox(height: 18),
            // Zorar el sign up
            ElevatedButton(
              onPressed: isLoading ? null : register,
              child: Text(isLoading ? 'Please wait...' : 'Continue'),
            ),
          ],
        ),
      ),
      const SizedBox(height: 10),
      // Cardeen byshar7o eh elly hay7sal ba3d keda
      const SectionTitle('What happens next'),
      const InfoCard(
        IconBox(Icon(Icons.mark_email_read_outlined)),
        'Verify your email',
        'Firebase sends a link to your inbox',
      ),
      const InfoCard(
        IconBox(Icon(Icons.badge_outlined)),
        'Set up your profile',
        'Choose customer or technician',
      ),
    ]);
  }
}
