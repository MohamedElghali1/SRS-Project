// FR-02: log in with email and password through Firebase.
// Shashet el login: email w password, w 3 accounts lel tagroba
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../../core/data/app_data.dart';
import '../../core/data/validators.dart';
import '../../core/widgets/app_widgets.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

// Hena el variables w el functions beta3et el shasha
class _LoginScreenState extends State<LoginScreen> {
  // Da mofta7 el form, beh bne3raf law kol el 5anat maktooba sa7
  final _formKey = GlobalKey<FormState>();
  // Controller = byemsek el kalam elly maktoob fel 5ana
  final emailController = TextEditingController();
  final passwordController = TextEditingController();
  // El password bayen wala met5abby
  bool isPasswordVisible = false;
  // true = mestaneyeen Firebase yrod
  bool isLoading = false;

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    emailController.dispose();
    passwordController.dispose();
    super.dispose();
  }

  // When the login works, AuthGate opens the right home. We only close this
  // screen, which is on top of it.
  // Future + async = function feeha entezar
  Future<void> login() async {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_formKey.currentState!.validate()) {
      return;
    }
    // Ne2fel el zorar w nektob please wait
    setState(() {
      isLoading = true;
    });
    // try = garrab, w law 7asal error roo7 3ala catch
    try {
      // Hena bnes2al Firebase: el email w el password dol sa7?
      await FirebaseAuth.instance.signInWithEmailAndPassword(
        // .text = el kalam elly maktoob, trim() betsheel el masafat
        email: emailController.text.trim(),
        password: passwordController.text,
      );
      closeScreen();
    // Firebase rafad. e gowaha sabab el rafd
    } on FirebaseAuthException catch (e) {
      showError(e);
    }
  }

  // Ne2fel el shasha di, fa yezhar el home elly AuthGate fata7o ta7tha
  void closeScreen() {
    // mounted = el shasha lessa maftoo7a
    if (mounted) {
      Navigator.pop(context);
    }
  }

  // The first tap creates the demo account in Firebase. Later taps log in.
  // Lama ndoos 3ala account men beto3 el tagroba
  Future<void> openDemo(String email) async {
    // Nektob el email w el password lewa7dena
    emailController.text = email;
    // Ngeeb el password men el Map bel email
    passwordController.text = demoAccounts[email] ?? '';
    setState(() {
      isLoading = true;
    });
    try {
      // Awel mara: ne3mel el account fe Firebase
      await FirebaseAuth.instance.createUserWithEmailAndPassword(
        email: emailController.text,
        password: passwordController.text,
      );
      closeScreen();
    } on FirebaseAuthException catch (e) {
      // El account mawgood 2ablena? 5alas, e3mel login 3ady
      if (e.code == 'email-already-in-use') {
        login();
      } else {
        showError(e);
      }
    }
  }

  // Btwarry el user el moshkela b kalam mafhoom
  void showError(FirebaseAuthException e) {
    if (!mounted) {
      return; // the user already left this screen
    }
    setState(() {
      // Neraga3 el zorar yeshta8al
      isLoading = false;
    });
    // || = aw. Ay wa7da men dol ma3naha el bayanat ghalat
    if (e.code == 'invalid-credential' ||
        e.code == 'wrong-password' ||
        e.code == 'user-not-found') {
      showMessage(context, 'Wrong email or password.');
    } else {
      // ?? = law Firebase mab3atsh kalam, esta3mel kalamna
      showMessage(context, e.message ?? 'Login failed. Try again.');
    }
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    return AppPage('Welcome back', subtitle: 'Sign in to your account', [
      // El Form byelem kol el 5anat ta7t mofta7 wa7ed
      Form(key: _formKey, child: buildFields()),
      // 3 accounts gahzeen lel demo
      const SectionTitle('Try a demo account'),
      // Sara: customer
      InfoCard(
        const Avatar('Sara Adel'),
        'Sara Adel',
        'Customer',
        trailing: const Icon(Icons.chevron_right),
        onTap: () {
          openDemo('sara@example.com');
        },
      ),
      // Omar: technician
      InfoCard(
        const Avatar('Omar Hassan'),
        'Omar Hassan',
        'Technician',
        trailing: const Icon(Icons.chevron_right),
        onTap: () {
          openDemo('omar@example.com');
        },
      ),
      // El admin
      InfoCard(
        const Avatar('Admin'),
        'Site Admin',
        'Administrator',
        trailing: const Icon(Icons.chevron_right),
        onTap: () {
          openDemo('admin@example.com');
        },
      ),
    ]);
  }

  // 2asamna el shasha 3ashan el build matb2ash taweela
  Widget buildFields() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        // 5anet el email
        TextFormField(
          controller: emailController,
          // Yefta7 keyboard feeh @
          keyboardType: TextInputType.emailAddress,
          decoration: const InputDecoration(labelText: 'Email'),
          // El function elly betshoof el kalam sa7 (men validators.dart)
          validator: checkEmail,
        ),
        const SizedBox(height: 16),
        // 5anet el password
        TextFormField(
          controller: passwordController,
          // true = no2at badal el 7orouf
          obscureText: !isPasswordVisible,
          decoration: InputDecoration(
            labelText: 'Password',
            // El 3een elly tebayyen aw te5abby el password
            suffixIcon: IconButton(
              onPressed: () {
                setState(() {
                  // ! bte2leb: true teb2a false w el 3aks
                  isPasswordVisible = !isPasswordVisible;
                });
              },
              icon: Icon(
                isPasswordVisible ? Icons.visibility : Icons.visibility_off,
              ),
            ),
          ),
          validator: checkPassword,
        ),
        const SizedBox(height: 16),
        // Zorar el login. null = el zorar ma2fool w e7na mestaneyeen
        ElevatedButton(
          onPressed: isLoading ? null : login,
          child: Text(isLoading ? 'Please wait...' : 'Sign in'),
        ),
        const SizedBox(height: 8),
      ],
    );
  }
}
