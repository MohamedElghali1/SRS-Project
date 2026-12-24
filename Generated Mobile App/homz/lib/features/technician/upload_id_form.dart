// FR-17: a new technician chooses a category and sends an ID photo.
// El technician el gedeed bye5tar category w yeb3at soret beta2to
import 'package:flutter/material.dart';
import '../../core/data/app_data.dart';
import '../../core/data/validators.dart';
import '../../core/widgets/app_widgets.dart';
import 'technician_logic.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class UploadIdForm extends StatefulWidget {
  // Function men el home, bnendahha 3ashan teta7addes
  final Function() onDone;

  const UploadIdForm(this.onDone, {super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<UploadIdForm> createState() => _UploadIdFormState();
}

// El sho8l beta3 el form
class _UploadIdFormState extends State<UploadIdForm> {
  // Da mofta7 el form, beh bne3raf law kol el 5anat maktooba sa7
  final _formKey = GlobalKey<FormState>();
  final photoController = TextEditingController();
  // Law 3ando category 2adeema ebda2 beeha, law la2 fady
  String categoryName = currentUser!.category?.name ?? '';

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    photoController.dispose();
    super.dispose();
  }

  // Lama ndoos send ID
  void upload() {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_formKey.currentState!.validate()) {
      return;
    }
    // Ndawar 3al category elly esmaha me5tar
    for (var category in activeCategories()) {
      if (category.name == categoryName) {
        // La2enaha: e7faz w 2ool tamam
        uploadId(currentUser!, category, photoController.text.trim());
        showMessage(context, 'ID sent. An administrator will check it.');
        widget.onDone();
        // 5alas, matkammelsh lel ta7t
        return;
      }
    }
    // Weselna hena ya3ni ma5tarsh category
    showMessage(context, 'Choose your category first.');
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    final user = currentUser!;
    // El kalam byetghayar 7asab el 7ala
    String message = 'Send your ID to get approved and see jobs.';
    // Etrafad: yeb3at wa7da gedeeda
    if (user.approval == 'Rejected') {
      message = 'Your ID was rejected. Send a new one.';
    // Ba3at w mestanny
    } else if (user.idPhoto.isNotEmpty) {
      message = 'Your ID is waiting for an administrator.';
    }

    // Asamy el categories lel zorar
    List<String> names = [];
    for (var category in activeCategories()) {
      names.add(category.name);
    }

    // El form kolo
    return Form(
      key: _formKey,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          BoxCard([Text(message)]),
          const SectionTitle('Your category'),
          // E5teyar el category
          ChoiceRow(names, categoryName, (value) {
            setState(() {
              categoryName = value;
            });
          }),
          const SectionTitle('Your ID'),
          // Link soret el beta2a, w zorar sample lel tagroba
          TextFormField(
            controller: photoController,
            decoration: InputDecoration(
              labelText: 'Link to your ID photo',
              suffixIcon: TextButton(
                onPressed: () {
                  photoController.text = 'assets/images/sample_id.png';
                },
                child: const Text('Sample'),
              ),
            ),
            // Etneen wara ba3d: maktooba? ba3dein link sa7?
            validator: (value) {
              return checkRequired(value) ?? checkPhoto(value);
            },
          ),
          const SizedBox(height: 16),
          // Zorar el ersal
          ElevatedButton(onPressed: upload, child: const Text('Send ID')),
        ],
      ),
    );
  }
}
