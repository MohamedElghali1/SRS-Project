// FR-08 and FR-09: compare the quotations of a request and accept one.
// Shashet mo2arnet el as3ar w 2obool wa7ed menhom
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/app_data.dart';
import '../../core/data/models.dart';
import '../../core/widgets/app_widgets.dart';
import '../booking/booking_screen.dart';
import 'customer_logic.dart';
import 'request_details.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class RequestScreen extends StatefulWidget {
  // El talab elly dosna 3aleh fel home
  final ServiceRequest request;

  const RequestScreen(this.request, {super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<RequestScreen> createState() => _RequestScreenState();
}

// El sho8l beta3 el shasha
class _RequestScreenState extends State<RequestScreen> with LiveData {
  // Benratteb bel se3r fel awel
  String sortBy = 'Price';

  // Teftah shashet el 7agz
  Future<void> openBooking(Booking booking) async {
    // push = efta7 shasha gedeeda fo2 di. await = estanna l7ad ma te2fel
    await Navigator.push(
      context,
      MaterialPageRoute(builder: (context) => BookingScreen(booking)),
    );
    // El data momken teb2a etghayaret, fa nersem el shasha tany
    setState(() {});
  }

  // Lama ndoos accept
  void accept(Quotation quotation) {
    // El logic hya elly bte3mel el 7agz
    final booking = acceptQuotation(quotation);
    showMessage(context, 'Quotation accepted. Your booking is confirmed.');
    // W nefta7o 3ala tool
    openBooking(booking);
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    final request = widget.request;
    // null = lessa mafeesh 7agz
    final Booking? booking = request.booking;
    // El as3ar metrateba 7asab e5teyar el user
    final quotations = sortedQuotations(request, sortBy);

    // Awel 7aga: tafaseel el talab
    List<Widget> items = [RequestDetails(request)];
    // Law et7agaz, 7ot card yewaddy lel 7agz
    if (booking != null) {
      items.add(
        InfoCard(
          const IconBox(Icon(Icons.event_available)),
          'This request is booked',
          'Open booking #${booking.number}',
          trailing: const Icon(Icons.chevron_right),
          onTap: () {
            openBooking(booking);
          },
        ),
      );
    }

    // 3adad el as3ar
    items.add(SectionTitle('Quotations (${quotations.length})'));
    // Tarteeb bel se3r aw bel ta2yeem
    items.add(
      ChoiceRow(const ['Price', 'Rating'], sortBy, (value) {
        setState(() {
          sortBy = value;
        });
      }),
    );
    items.add(const SizedBox(height: 14));
    // Card le kol se3r
    for (var quotation in quotations) {
      items.add(buildQuotation(quotation));
    }
    // Lessa ma7addish ba3at se3r
    if (quotations.isEmpty) {
      items.add(
        const BoxCard([
          Text('No quotations yet. Technicians were notified.'),
        ]),
      );
    }
    return AppPage(
      'Your request',
      picture: SkyCircle(request.category.icon, 84),
      items,
    );
  }

  // Card se3r wa7ed
  Widget buildQuotation(Quotation quotation) {
    List<Widget> children = [
      // El soora, el esm w el ta2yeem, w el se3r 3al yemeen
      Row(
        children: [
          Avatar(quotation.technician.name),
          const SizedBox(width: 12),
          // El esm ya5od el makan elly fadel, fa el se3r yeroo7 a5er el satr
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(quotation.technician.name),
                Text(
                  ratingText(quotation.technician),
                  style: Theme.of(context).textTheme.bodySmall,
                ),
              ],
            ),
          ),
          Text(
            '${quotation.price} EGP',
            style: Theme.of(context).textTheme.titleMedium,
          ),
        ],
      ),
    ];
    // Law el technician katab mola7za
    if (quotation.note.isNotEmpty) {
      children.add(const SizedBox(height: 12));
      children.add(Text(quotation.note));
    }
    // Zorar accept yezhar bas law lessa ma7agaznash
    if (widget.request.booking == null) {
      children.add(const SizedBox(height: 14));
      children.add(
        ElevatedButton(
          onPressed: () {
            accept(quotation);
          },
          child: const Text('Accept'),
        ),
      );
    }
    return BoxCard(children);
  }
}
