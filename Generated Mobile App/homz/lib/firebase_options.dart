// Made by "flutterfire configure". It connects the app to our Firebase project.
// El file da byerbot el app b Firebase project HOMZ. Mat8ayyarsh feeh 7aga b 2eedak
// These values are not passwords. They only tell the app which project to use.
import 'package:firebase_core/firebase_core.dart' show FirebaseOptions;
import 'package:flutter/foundation.dart' show defaultTargetPlatform, kIsWeb, TargetPlatform;

class DefaultFirebaseOptions {
  static FirebaseOptions get currentPlatform {
    if (kIsWeb) return web;
    switch (defaultTargetPlatform) {
      case TargetPlatform.android:
        return android;
      default:
        throw UnsupportedError('Not configured. Run flutterfire configure.');
    }
  }

  static const FirebaseOptions web = FirebaseOptions(
    apiKey: 'AIzaSyCaUPVt3S5vKPn7Oplbam9wbXDKaQ5nlRw',
    appId: '1:277021119600:web:a56eefc594d45cb418d0b5',
    messagingSenderId: '277021119600',
    projectId: 'homz-app-21093b',
    authDomain: 'homz-app-21093b.firebaseapp.com',
    storageBucket: 'homz-app-21093b.firebasestorage.app',
  );

  static const FirebaseOptions android = FirebaseOptions(
    apiKey: 'AIzaSyAdXIsuMs6ojF8sfdx2IX08XHjQ3FsAARw',
    appId: '1:277021119600:android:b98098bc650325d718d0b5',
    messagingSenderId: '277021119600',
    projectId: 'homz-app-21093b',
    storageBucket: 'homz-app-21093b.firebasestorage.app',
  );
}
