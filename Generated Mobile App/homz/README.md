# HOMZ

A Flutter app for home repairs. Made by Ali, Ghali and Mostafa.

## Run

You need Flutter 3.50 or newer. In the `homz` folder:

```
flutter pub get
flutter run -d chrome
```

The app is already connected to our Firebase project, HOMZ. It is used for login only.

## Android

Building needs a Java JDK 17 (Android Studio includes one).

```
flutter build apk
```

The file is `build/app/outputs/flutter-apk/app-release.apk`. Copy it to the phone and open it. Or connect the phone and use `flutter run`.

## Demo accounts

Tap Sign in, then choose a demo account. The first tap creates it in Firebase.

The requests and bookings are in Dart lists, so they start again when the app closes.

## Use another Firebase project

1. Open https://console.firebase.google.com and add a project.
2. Go to Authentication, Sign-in method. Turn on Email/Password.
3. Run these commands in the `homz` folder:

```
npm install -g firebase-tools
firebase login
dart pub global activate flutterfire_cli
flutterfire configure
```

Choose your project, then android and web. This replaces `lib/firebase_options.dart`.
