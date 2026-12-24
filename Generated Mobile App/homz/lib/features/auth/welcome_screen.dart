// The first screen: a picture, the name of the app and two buttons.
// Awel shasha: soora w zorareen, sign in aw account gedeed
import 'package:flutter/material.dart';
import 'login_screen.dart';
import 'register_screen.dart';

// StatelessWidget ya3ni el shasha di sabta, mafehash 7aga betetghayar
class WelcomeScreen extends StatelessWidget {
  const WelcomeScreen({super.key});

  // Teftah ay shasha fo2 di
  void openScreen(BuildContext context, Widget screen) {
    Navigator.push(context, MaterialPageRoute(builder: (context) => screen));
  }

  // build hya elly betersem el shasha
  @override
  Widget build(BuildContext context) {
    final textTheme = Theme.of(context).textTheme;
    return Scaffold(
      body: ListView(
        padding: const EdgeInsets.fromLTRB(32, 60, 32, 30),
        children: [
          // El logo w gambo el esm
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Image.asset('assets/images/logo.png', height: 28),
              const SizedBox(width: 10),
              const Text(
                'HOMZ',
                style: TextStyle(fontSize: 24, fontWeight: FontWeight.w500),
              ),
            ],
          ),
          const SizedBox(height: 16),
          Image.asset('assets/images/hero.png', height: 290),
          const SizedBox(height: 14),
          // \n = enzel satr gedeed
          Text(
            'Home Repairs,\nMade Simple',
            textAlign: TextAlign.center,
            style: textTheme.headlineLarge,
          ),
          const SizedBox(height: 12),
          const Text(
            'Trusted technicians and clear prices',
            textAlign: TextAlign.center,
          ),
          const SizedBox(height: 28),
          ElevatedButton(
            onPressed: () {
              openScreen(context, const LoginScreen());
            },
            child: const Text('Sign in'),
          ),
          const SizedBox(height: 12),
          OutlinedButton(
            onPressed: () {
              openScreen(context, const RegisterScreen());
            },
            child: const Text('Create account'),
          ),
        ],
      ),
    );
  }
}
