// One booking in a list. Used by the customer, technician and admin screens.
// Card 7agz wa7ed, mesta3mel 3and el customer w el technician w el admin
import 'package:flutter/material.dart';
import '../../core/data/app_data.dart';
import '../../core/data/models.dart';
import '../../core/widgets/app_widgets.dart';

// StatelessWidget ya3ni el shasha di sabta, mafehash 7aga betetghayar
class BookingCard extends StatelessWidget {
  final Booking booking;
  // E5teyary: 3and el admin el card mabyefta7sh 7aga
  final Function()? onTap;

  const BookingCard(this.booking, {super.key, this.onTap});

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    final quotation = booking.quotation;
    final request = quotation.request;

    // Show the other person, not the user who is looking.
    // El customer byshoof esm el technician
    String person = quotation.technician.name;
    // El technician byshoof esm el customer
    if (currentUser == quotation.technician) {
      person = request.customer.name;
    // El admin byshoof el etneen
    } else if (currentUser!.role == 'Administrator') {
      person = '${request.customer.name} with ${quotation.technician.name}';
    }
    // $ gowa el kalam = 7ot el 2eema hena
    String details = '#${booking.number} · ${quotation.price} EGP · $person';
    // Law madfoo3 zawwed kelmet paid
    if (booking.paid) {
      details = '$details · paid';
    }

    // InfoTile = satr feeh icon w 3enwan w kalam, men gher card
    return InfoTile(
      EmojiBox(request.category.icon),
      request.description,
      details,
      // El 7ala b loonha 3al yemeen
      trailing: StatusTag(booking.status),
      onTap: onTap,
    );
  }
}
