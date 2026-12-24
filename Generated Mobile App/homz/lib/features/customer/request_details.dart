// The details of a request, in two cards. The customer and the technician both see this.
// Card tafaseel el talab. El customer w el technician byshofo nafs el card
import 'package:flutter/material.dart';
import '../../core/data/models.dart';
import '../../core/widgets/app_widgets.dart';

// StatelessWidget ya3ni el shasha di sabta, mafehash 7aga betetghayar
class RequestDetails extends StatelessWidget {
  // El talab elly han3redo
  final ServiceRequest request;

  const RequestDetails(this.request, {super.key});

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    // El category w el esm, el moshkela, w el soora law fe
    List<Widget> items = [
      ValueRow('Category', request.category.name),
      ValueRow('Customer', request.customer.name),
      const SizedBox(height: 6),
      Padding(
        padding: const EdgeInsets.all(6),
        child: Text(request.description),
      ),
    ];
    // Law fe soora bas zawwedha
    if (request.photo.isNotEmpty) {
      items.add(const SizedBox(height: 10));
      items.add(PhotoBox(request.photo));
    }
    // Card el tafaseel, w ta7to card el yom w el 3enwan
    return Column(
      children: [
        BoxCard(items),
        VisitCard(request.dayText(), request.address),
      ],
    );
  }
}
