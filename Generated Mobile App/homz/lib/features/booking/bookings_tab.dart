// FR-11: the list of bookings. The customer and the technician use this tab.
// Tab el 7ogozat, lel customer w el technician
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/app_data.dart';
import '../../core/widgets/app_widgets.dart';
import 'booking_card.dart';
import 'booking_logic.dart';
import 'booking_screen.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class BookingsTab extends StatefulWidget {
  const BookingsTab({super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<BookingsTab> createState() => _BookingsTabState();
}

// El sho8l beta3 el tab
class _BookingsTabState extends State<BookingsTab> with LiveData {
  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    // List fadya hanemlaha b cards
    List<Widget> items = [];
    // Card le kol 7agz beta3 el user da
    for (var booking in bookingsOf(currentUser!)) {
      items.add(
        BookingCard(
          booking,
          onTap: () async {
            // push = efta7 shasha gedeeda fo2 di. await = estanna l7ad ma
            // te2fel
            await Navigator.push(
              context,
              MaterialPageRoute(builder: (context) => BookingScreen(booking)),
            );
            // El data momken teb2a etghayaret, fa nersem el shasha tany
            setState(() {}); // the booking may have changed
          },
        ),
      );
    }
    // Mafeesh 7ogozat lessa
    if (items.isEmpty) {
      items.add(const BoxCard([Text('No bookings yet.')]));
    }
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: items,
    );
  }
}
