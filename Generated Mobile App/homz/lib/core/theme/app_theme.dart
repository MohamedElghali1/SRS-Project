// One theme for the whole app: colors, text styles, buttons, cards and fields.
// Kol el alwan w el ashkal hena mara wa7da. Ghayar hena, el app kolo yetghayar
import 'package:flutter/material.dart';

// El loon el ghame2: el kalam w el zorar. 0xFF ya3ni mesh shaffaf
const Color inkColor = Color(0xFF363437);
// Abyad mayel lel lavender, da loon 5alfeyet kol shasha
const Color pageColor = Color(0xFFF8F7FA);
// Ramady fate7: wara el icons w el bar elly ta7t
const Color softColor = Color(0xFFEFEEF2);
// Lel kalam el so8ayar
const Color mutedColor = Color(0xFF6F6D75);
// El dayra elly 7awaleen el categories
const Color purpleColor = Color(0xFFA97BD1);
// Azra2 = sha8al, a5dar = tamam, a7mar = marfood aw malghy
const Color blueColor = Color(0xFF2F6CA3);
const Color greenColor = Color(0xFF0B7A4B);
const Color redColor = Color(0xFFC9342B);

// ThemeData = shakl el app kolo
final ThemeData appTheme = ThemeData(
  // El kalam el 3ady b Google Sans, el files fe assets/fonts
  fontFamily: 'GoogleSans',
  // Flutter bye3mel alwan mashya ma3 ba3d men loon wa7ed
  colorScheme: ColorScheme.fromSeed(
    seedColor: inkColor,
    primary: inkColor,
    error: redColor,
  ),
  scaffoldBackgroundColor: pageColor,
  // A7gam el kalam. El 3anaween b 5at SourceSerif, da elly 7orofo leeha deyool
  textTheme: const TextTheme(
    // El kebir awy: shashet el welcome
    headlineLarge: TextStyle(
      fontFamily: 'SourceSerif',
      fontSize: 34,
      height: 1.15,
      color: inkColor,
    ),
    // 3enwan kol shasha
    titleLarge: TextStyle(
      fontFamily: 'SourceSerif',
      fontSize: 27,
      color: inkColor,
    ),
    // 3enwan so8ayar gowa el shasha
    titleMedium: TextStyle(
      fontSize: 15,
      fontWeight: FontWeight.w500,
      color: inkColor,
    ),
    // El kalam el 3ady
    bodyMedium: TextStyle(fontSize: 15, color: inkColor),
    // El kalam el ramady el so8ayar
    bodySmall: TextStyle(fontSize: 13, color: mutedColor),
  ),
  // Kol Card fel app: abyad, medawwar, w leeh dell 5afeef
  cardTheme: CardThemeData(
    color: Colors.white,
    elevation: 5,
    shadowColor: Colors.black26,
    margin: const EdgeInsets.only(bottom: 12),
    // Yo2os el atraf 3ashan loon el dosa mayetla3sh barra el card
    clipBehavior: Clip.antiAlias,
    // 16 = ad eh el atraf medawwara
    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
  ),
  // El zorar el asasy: ghame2 w kalamo abyad
  elevatedButtonTheme: ElevatedButtonThemeData(
    style: ElevatedButton.styleFrom(
      backgroundColor: inkColor,
      foregroundColor: Colors.white,
      elevation: 5,
      padding: const EdgeInsets.all(18),
    ),
  ),
  // El zorar el tany: abyad men gher berwaz
  outlinedButtonTheme: OutlinedButtonThemeData(
    style: OutlinedButton.styleFrom(
      backgroundColor: Colors.white,
      foregroundColor: inkColor,
      elevation: 2,
      shadowColor: Colors.black26,
      side: BorderSide.none,
      padding: const EdgeInsets.all(18),
    ),
  ),
  // Shakl kol 5anat el ketaba. El esm bytla3 fo2 lama nekteb
  inputDecorationTheme: InputDecorationTheme(
    filled: true,
    fillColor: Colors.white,
    contentPadding: const EdgeInsets.fromLTRB(16, 10, 16, 10),
    border: OutlineInputBorder(
      borderRadius: BorderRadius.circular(12),
      // Men gher 5at ta7t el 5ana
      borderSide: BorderSide.none,
    ),
  ),
);
