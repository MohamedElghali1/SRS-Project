// FR-07: the technician reads a request and sends a price.
// El technician bye2ra el talab w yeb3at se3ro
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/app_data.dart';
import '../../core/data/models.dart';
import '../../core/data/validators.dart';
import '../../core/theme/app_theme.dart';
import '../../core/widgets/app_widgets.dart';
import '../customer/request_details.dart';
import 'technician_logic.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class SendQuotationScreen extends StatefulWidget {
  // El talab elly das 3aleh
  final ServiceRequest request;

  const SendQuotationScreen(this.request, {super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<SendQuotationScreen> createState() => _SendQuotationScreenState();
}

// El sho8l beta3 el shasha
class _SendQuotationScreenState extends State<SendQuotationScreen> with LiveData {
  // Da mofta7 el form, beh bne3raf law kol el 5anat maktooba sa7
  final _formKey = GlobalKey<FormState>();
  // Controller lel se3r w wa7ed lel mola7za
  final priceController = TextEditingController();
  final noteController = TextEditingController();

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    priceController.dispose();
    noteController.dispose();
    super.dispose();
  }

  // Lama ndoos send quotation
  void send() {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_formKey.currentState!.validate()) {
      return;
    }
    // Neb3at kol 7aga lel logic
    sendQuotation(
      widget.request,
      currentUser!,
      // int.parse bt7awel el kalam le raqam
      int.parse(priceController.text.trim()),
      noteController.text.trim(),
    );
    showMessage(context, 'Quotation sent.');
    // Nerga3 lel shasha elly fatet
    Navigator.pop(context);
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    // Tafaseel el talab el awel
    List<Widget> items = [RequestDetails(widget.request)];
    // Se3ro el 2adeem law ba3at 2abl keda
    final Quotation? old = myQuotation(widget.request, currentUser!);
    // Warreeh se3ro el 2adeem
    if (old != null) {
      items.add(
        InfoCard(
          const IconBox(Icon(Icons.check, color: greenColor)),
          'You sent ${old.price} EGP',
          'Send a new price to change it.',
        ),
      );
    }
    items.add(const SectionTitle('Your price'));
    items.add(
      Form(
        key: _formKey,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // El se3r, arqam bas
            TextFormField(
              controller: priceController,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(labelText: 'Price in EGP'),
              validator: checkPrice,
            ),
            const SizedBox(height: 16),
            // Mola7za e5teyary
            TextFormField(
              controller: noteController,
              maxLines: 3,
              decoration: const InputDecoration(labelText: 'Note (optional)'),
            ),
            const SizedBox(height: 16),
            // Zorar el ersal
            ElevatedButton(
              onPressed: send,
              child: const Text('Send quotation'),
            ),
          ],
        ),
      ),
    );
    return AppPage(
      'Send a quotation',
      picture: SkyCircle(widget.request.category.icon, 84),
      items,
    );
  }
}
