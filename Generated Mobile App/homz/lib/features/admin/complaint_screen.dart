// FR-21: read a complaint and write the decision.
// El admin bye2ra el shakwa w yektob 2araro
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/models.dart';
import '../../core/data/validators.dart';
import '../../core/widgets/app_widgets.dart';
import '../booking/booking_card.dart';
import 'admin_logic.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class ComplaintScreen extends StatefulWidget {
  // El shakwa elly fata7naha
  final Complaint complaint;

  const ComplaintScreen(this.complaint, {super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<ComplaintScreen> createState() => _ComplaintScreenState();
}

// El sho8l beta3 el shasha
class _ComplaintScreenState extends State<ComplaintScreen> with LiveData {
  // Da mofta7 el form, beh bne3raf law kol el 5anat maktooba sa7
  final _formKey = GlobalKey<FormState>();
  final decisionController = TextEditingController();

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    decisionController.dispose();
    super.dispose();
  }

  // Lama ndoos resolve
  void resolve() {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_formKey.currentState!.validate()) {
      return;
    }
    // El logic bte7faz el 2arar w te2ool lel etneen
    resolveComplaint(widget.complaint, decisionController.text.trim());
    showMessage(context, 'Complaint resolved.');
    // Nerga3 lel shakawy
    Navigator.pop(context);
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    final complaint = widget.complaint;
    // El 7agz w kalam el shakwa
    List<Widget> items = [
      BookingCard(complaint.booking),
      const SizedBox(height: 10),
      ChatBubble(complaint.text, false),
    ];
    // Fe 2arar 2abl keda? E3redo bas
    if (complaint.decision.isNotEmpty) {
      items.add(ChatBubble(complaint.decision, true));
    } else {
      items.add(
        // Lessa? E3red 5ana yektob feeha
        Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              // El 2arar, lazem yetmely
              TextFormField(
                controller: decisionController,
                maxLines: 3,
                decoration: const InputDecoration(labelText: 'Your decision'),
                validator: checkRequired,
              ),
              const SizedBox(height: 14),
              // Zorar el 7al
              ElevatedButton(onPressed: resolve, child: const Text('Resolve')),
            ],
          ),
        ),
      );
    }
    return AppPage('Complaint', items);
  }
}
