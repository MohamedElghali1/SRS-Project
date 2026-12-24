// Main app configuration: the name, the theme and the first screen.
// E3dadat el app: el esm, el shakl, w awel shasha
import 'package:flutter/material.dart';
import '../core/theme/app_theme.dart';
import 'auth_gate.dart';

// El widget el kebir elly gowah el app kolo. StatelessWidget ya3ni el shasha di
// sabta, mafehash 7aga betetghayar
class HomzApp extends StatelessWidget {
  const HomzApp({super.key});

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    // MaterialApp byedina el theme w el tana2ol been el shashat
    return MaterialApp(
      // Esm el app
      title: 'HOMZ',
      // Neshel kelmet DEBUG el 7amra elly fel rokn
      debugShowCheckedModeBanner: false,
      // El alwan w el 5atoot gaya men app_theme.dart
      theme: appTheme,
      // Awel 7aga teftah: AuthGate, w howa y2arar anhy shasha
      home: const AuthGate(),
    );
  }
}
