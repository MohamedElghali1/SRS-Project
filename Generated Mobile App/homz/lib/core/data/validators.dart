// Rules for the form fields. Each function returns an error message,
// or null when the value is valid.
// null = kol 7aga tamam. Kalam = da el error elly byezhar ta7t el 5ana

// El 5ana di lazem tetmely
String? checkRequired(String? value) {
  // trim() betsheel el masafat, 3ashan 7ad mayektebsh masafat bas
  if (value == null || value.trim().isEmpty) {
    return 'This field is required';
  }
  return null;
}

// Bt2akked en da shakl email
String? checkEmail(String? value) {
  if (value == null || value.isEmpty) {
    return 'Email is required';
  }
  // RegExp = shakl el kalam: 7aga @ 7aga . 7aga
  if (!RegExp(r'^[^@]+@[^@]+\.[^@]+').hasMatch(value.trim())) {
    return 'Please enter a valid email';
  }
  return null;
}

// El password lazem 6 7orouf aw aktar, Firebase byrfod a2al men keda
String? checkPassword(String? value) {
  if (value == null || value.isEmpty) {
    return 'Password is required';
  }
  // length = 3adad el 7orouf
  if (value.length < 6) {
    return 'Password must be at least 6 characters';
  }
  return null;
}

// El se3r men 1 le 999999
String? checkPrice(String? value) {
  // Awel raqam men 1 le 9, w ba3do l7ad 5 arqam. Fa 0 w el 7orouf marfoodeen
  if (value == null || !RegExp(r'^[1-9][0-9]{0,5}$').hasMatch(value.trim())) {
    return 'Enter a price from 1 to 999999';
  }
  return null;
}

// Raqam el card 16 raqam
String? checkCard(String? value) {
  // 4 magmoo3at, kol wa7da 4 arqam, w el masafa e5teyary
  if (value == null || !RegExp(r'^([0-9]{4} ?){4}$').hasMatch(value.trim())) {
    return 'Enter the 16 digits of the card';
  }
  return null;
}

// A photo is a link from the internet or one of our sample images.
// El soora e5teyary, bas law maktooba lazem teb2a link sa7
String? checkPhoto(String? value) {
  // Fadya? 3ady, mafeesh moshkela
  if (value == null || value.trim().isEmpty) {
    return null;
  }
  // Ya link byebda2 b https:// ya soora men beto3 el app
  if (!RegExp(r'^(https://|assets/images/sample)').hasMatch(value.trim())) {
    return 'The link must start with https://';
  }
  return null;
}
