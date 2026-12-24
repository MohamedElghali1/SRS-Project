# HOMZ

A Flutter app for home repairs. Made by Ali, Ghali and Mostafa.

## Run

You need Flutter 3.50 or newer. In the `homz` folder:

```
flutter pub get
flutter run -d chrome
```

The app is already connected to our Firebase project, HOMZ. Firebase Authentication handles login and Cloud Firestore keeps the data. Do the [Firestore setup](#firestore-setup-once) once before the first run.

## Android

Building needs a Java JDK 17 (Android Studio includes one).

```
flutter build apk
```

The file is `build/app/outputs/flutter-apk/app-release.apk`. Copy it to the phone and open it. Or connect the phone and use `flutter run`.

## Demo accounts

Tap Sign in, then choose a demo account. The first tap creates it in Firebase.

The data is saved in Cloud Firestore and shared between devices.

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

## Firestore setup (once)

Steps 1 and 2 are already done for our project (database in `europe-west3`). After changing `firestore.rules`, publish it again.

1. Firebase console, project `homz-app-21093b`: Firestore Database > Create database.
2. Open the Rules tab, paste the content of `firestore.rules`, then Publish.
3. Authentication > Users > Add user: your own admin email and a strong password.
4. Firestore > Start collection `users`. Document ID = that email (lowercase). Fields:
   `name` (string), `role` = `Administrator`, `phone` = empty string,
   `address` = empty string, `approval` = `Pending` (string), `active` = true (boolean).
5. Log in to the app as that admin. The demo data is added to the empty database.

The demo admin profile `users/admin@example.com` exists in our project, so the Site Admin
button works. Its password is in the app code: anyone with the app can log in as
administrator. Delete that profile before real users join.
