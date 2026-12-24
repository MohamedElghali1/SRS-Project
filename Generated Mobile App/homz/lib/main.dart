// The starting point of the app.
// Awel file byeshta8al fel app kolo
// Da Flutter nafso: el zorar, el alwan, el shashat
import 'package:flutter/material.dart';
// Da elly bywasalna b Firebase
import 'package:firebase_core/firebase_core.dart';
import 'app/app.dart';
import 'core/data/app_data.dart';
import 'firebase_options.dart';

// main() hya awel function betetnafez. async 3ashan fe 7agat lazem nestanaha
void main() async {
  // Lazem de el awel: bet7ader Flutter abl ma nkalem Firebase
  WidgetsFlutterBinding.ensureInitialized();
  // await = estanna l7ad ma Firebase yegahez
  await Firebase.initializeApp(
    // Bya5od bayanat el project beta3na men firebase_options.dart
    options: DefaultFirebaseOptions.currentPlatform,
  );
  // Nemla el lists b bayanat tagroba (Sara w Omar w el ba2y)
  loadDemoData();
  // Hena el app byzhar 3al shasha
  runApp(const HomzApp());
}
