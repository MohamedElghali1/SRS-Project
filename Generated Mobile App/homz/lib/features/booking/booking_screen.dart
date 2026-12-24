// One booking: its steps, payment, review and complaints.
// Shashet 7agz wa7ed: el 5atawat, el daf3, el ta2yeem, w el shakawy
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/app_data.dart';
import '../../core/data/models.dart';
import '../../core/data/validators.dart';
import '../../core/theme/app_theme.dart';
import '../../core/widgets/app_widgets.dart';
import 'booking_logic.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class BookingScreen extends StatefulWidget {
  // El 7agz elly fata7nah
  final Booking booking;

  const BookingScreen(this.booking, {super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<BookingScreen> createState() => _BookingScreenState();
}

// El sho8l beta3 el shasha
class _BookingScreenState extends State<BookingScreen> with LiveData {
  // Formeen: wa7ed lel card w wa7ed lel shakwa. Kol wa7ed leeh mofta7
  final _cardKey = GlobalKey<FormState>();
  final _complaintKey = GlobalKey<FormState>();
  // Raqam card maktoob gahez lel demo
  final cardController = TextEditingController(text: '4242 4242 4242 4242');
  final reviewController = TextEditingController();
  final complaintController = TextEditingController();
  // Bnebda2 b 5 nogoom
  int stars = 5;

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    cardController.dispose();
    reviewController.dispose();
    complaintController.dispose();
    super.dispose();
  }

  // Lama ndoos pay
  void pay() {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_cardKey.currentState!.validate()) {
      return;
    }
    // Hane3raf el natega men payBooking
    bool approved = false;
    setState(() {
      approved = payBooking(widget.booking, cardController.text);
    });
    // Et2abal wala etrafad
    if (approved) {
      showMessage(context, 'Payment approved.');
    } else {
      showMessage(context, 'The card was declined. Try another one.');
    }
  }

  // Lama neb3at el ta2yeem
  void review() {
    setState(() {
      reviewBooking(widget.booking, stars, reviewController.text.trim());
    });
    showMessage(context, 'Thanks for your review.');
  }

  // Lama neb3at shakwa
  void complain() {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_complaintKey.currentState!.validate()) {
      return;
    }
    setState(() {
      sendComplaint(widget.booking, complaintController.text.trim());
      // Nefaddy el 5ana ba3d el ersal
      complaintController.clear();
    });
    showMessage(context, 'Complaint sent to the administrator.');
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    final booking = widget.booking;
    // Elly da5el howa el customer? El zorar byetghayar 3ala 7asab da
    final bool isCustomer = booking.quotation.request.customer == currentUser;
    // El sho8l 5eles?
    final bool isDone = booking.status == 'Completed';

    // Dayman byezharo: el 5atawat w el tafaseel
    List<Widget> items = [buildSteps(), buildDetails()];
    // 5eles w etdafa3: satr a5dar
    if (isDone && booking.paid) {
      items.add(
        InfoCard(
          const IconBox(Icon(Icons.check, color: greenColor)),
          'Paid ${booking.quotation.price} EGP',
          'By bank card',
        ),
      );
    }
    // 5eles w lessa madafa3sh, w el customer howa elly shayef: form el daf3
    if (isDone && !booking.paid && isCustomer) {
      items.add(buildPayment());
    }
    // Etqayem 2abl keda? E3red el ta2yeem
    if (booking.rating != null) {
      items.add(
        InfoCard(
          const IconBox(Icon(Icons.star, color: Colors.amber)),
          '${booking.rating} out of 5',
          booking.review,
        ),
      );
      // Lessa? 5ally el customer y2ayyem
    } else if (isDone && isCustomer) {
      items.add(buildReview());
    }
    // El shakwa lel customer bas
    if (isCustomer) {
      items.add(buildComplaints());
    }
    return AppPage(
      'Booking #${booking.number}',
      subtitle: booking.quotation.request.description,
      picture: SkyCircle(booking.quotation.request.category.icon, 84),
      items,
    );
  }

  // Zay el fatoora: el nas, el se3r, w ta7thom el yom w el 3enwan
  Widget buildDetails() {
    final quotation = widget.booking.quotation;
    final request = quotation.request;
    return Column(
      children: [
        BoxCard([
          ValueRow(
            'Customer',
            '${request.customer.name}\n${request.customer.phone}',
          ),
          ValueRow(
            'Technician',
            '${quotation.technician.name}\n${quotation.technician.phone}',
          ),
          ValueRow('Total', '${quotation.price} EGP'),
        ]),
        VisitCard(request.dayText(), request.address),
      ],
    );
  }

  // The four steps, with a check on the steps we already reached.
  // El 4 5atawat w el zorar elly ta7tehom
  Widget buildSteps() {
    final booking = widget.booking;
    // Law malghy, e3red kalam w 5alas
    if (booking.status == 'Cancelled') {
      return const InfoCard(
        IconBox(Icon(Icons.close, color: redColor)),
        'Cancelled',
        'This booking was cancelled.',
      );
    }

    List<Widget> steps = [];
    // true l7ad ma newsal lel 5atwa el 7aleya
    bool reached = true;
    // Nersem dayra w kelma le kol 5atwa
    for (var step in bookingSteps) {
      steps.add(
        Expanded(
          child: Column(
            children: [
              // Wesolnalha = 3alamet sa7, lessa = dayra fadya
              Icon(
                reached ? Icons.check_circle : Icons.circle_outlined,
                color: reached ? greenColor : Colors.black26,
              ),
              const SizedBox(height: 4),
              Text(
                step,
                textAlign: TextAlign.center,
                style: Theme.of(context).textTheme.bodySmall,
              ),
            ],
          ),
        ),
      );
      // Di el 5atwa el 7aleya, elly ba3daha lessa
      if (step == booking.status) {
        reached = false; // the steps after this one are not reached yet
      }
    }

    // El 5atawat gamb ba3d
    List<Widget> items = [
      Row(crossAxisAlignment: CrossAxisAlignment.start, children: steps),
    ];
    // El 5atwa el gaya
    final String? next = nextStatus(booking);
    // Zorar el 5atwa el gaya lel technician bas
    if (booking.quotation.technician == currentUser && next != null) {
      items.add(const SizedBox(height: 16));
      items.add(
        ElevatedButton(
          onPressed: () {
            setState(() {
              advanceBooking(booking);
            });
          },
          child: Text('Mark as $next'),
        ),
      );
    }
    // Zorar el el8a2 lel customer, w law lessa Booked bas
    if (booking.quotation.request.customer == currentUser &&
        booking.status == 'Booked') {
      items.add(const SizedBox(height: 16));
      items.add(
        OutlinedButton(
          // Ramady 3ashan yeban fo2 el card el abyad
          style: OutlinedButton.styleFrom(backgroundColor: softColor),
          onPressed: () {
            setState(() {
              cancelBooking(booking);
            });
          },
          child: const Text('Cancel booking'),
        ),
      );
    }
    return BoxCard(items);
  }

  // Form el daf3 (tagroba)
  Widget buildPayment() {
    return Form(
      key: _cardKey,
      child: BoxCard([
        Text('Pay by card', style: Theme.of(context).textTheme.titleMedium),
        const SizedBox(height: 4),
        Text(
          'Simulated payment. Use a card ending in 0002 to see a decline.',
          style: Theme.of(context).textTheme.bodySmall,
        ),
        const SizedBox(height: 12),
        // Raqam el card, checkCard betshoof enno 16 raqam
        TextFormField(
          controller: cardController,
          keyboardType: TextInputType.number,
          decoration: const InputDecoration(
            fillColor: pageColor,
            labelText: 'Card number',
          ),
          validator: checkCard,
        ),
        const SizedBox(height: 12),
        // Zorar el daf3 w 3aleh el se3r
        ElevatedButton(
          onPressed: pay,
          child: Text('Pay ${widget.booking.quotation.price} EGP'),
        ),
      ]),
    );
  }

  // El nogoom w el kalam
  Widget buildReview() {
    List<Widget> starButtons = [];
    // 5 zorar, kol wa7da negma
    for (int i = 1; i <= 5; i++) {
      starButtons.add(
        IconButton(
          onPressed: () {
            setState(() {
              // Das 3al negma raqam i? Yeb2a el ta2yeem i
              stars = i;
            });
          },
          icon: Icon(
            // Kol el nogoom l7ad el raqam da malyana
            i <= stars ? Icons.star : Icons.star_border,
            color: Colors.amber,
          ),
        ),
      );
    }
    return BoxCard([
      Text(
        'Rate ${widget.booking.quotation.technician.name}',
        style: Theme.of(context).textTheme.titleMedium,
      ),
      Row(mainAxisAlignment: MainAxisAlignment.center, children: starButtons),
      // Kalam e5teyary, 3ashan keda mafeesh validator
      TextField(
        controller: reviewController,
        maxLines: 2,
        decoration: const InputDecoration(
          fillColor: pageColor,
          labelText: 'How did it go?',
        ),
      ),
      const SizedBox(height: 12),
      // Zorar ersal el ta2yeem
      ElevatedButton(onPressed: review, child: const Text('Send review')),
    ]);
  }

  // El shakawy zay el chat, w ta7tehom 5anet shakwa gedeeda
  Widget buildComplaints() {
    List<Widget> items = [
      Text('Report a problem', style: Theme.of(context).textTheme.titleMedium),
      const SizedBox(height: 12),
    ];
    // Shakawy el 7agz da bas
    for (var complaint in complaints) {
      if (complaint.booking == widget.booking) {
        // Law el admin lessa marradsh
        String answer = 'Waiting for the administrator';
        // Radd? E3red el rad
        if (complaint.decision.isNotEmpty) {
          answer = 'Administrator: ${complaint.decision}';
        }
        // Kalam el customer 3al yemeen, w el rad 3al shemal
        items.add(ChatBubble(complaint.text, true));
        items.add(ChatBubble(answer, false));
      }
    }
    // 5anet el shakwa el gedeeda
    items.add(
      TextFormField(
        controller: complaintController,
        maxLines: 2,
        decoration: const InputDecoration(
          fillColor: pageColor,
          labelText: 'Describe the problem',
        ),
        validator: checkRequired,
      ),
    );
    items.add(const SizedBox(height: 12));
    // Zorar el ersal
    items.add(
      OutlinedButton(
        style: OutlinedButton.styleFrom(backgroundColor: softColor),
        onPressed: complain,
        child: const Text('Send complaint'),
      ),
    );
    // El form bel mofta7 beta3 el shakwa
    return Form(key: _complaintKey, child: BoxCard(items));
  }
}
