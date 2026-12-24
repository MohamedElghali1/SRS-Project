// FR-01: after verifying the email, a new user chooses a role and a name.
// El user el gedeed hena bye5tar howa customer wala technician w yektob esmo
import 'package:firebase_auth/firebase_auth.dart';
import '../../core/data/database.dart';
import 'package:flutter/material.dart';
import '../../core/data/models.dart';
import '../../core/data/validators.dart';
import '../../core/widgets/app_widgets.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class SetupProfileScreen extends StatefulWidget {
  // Function gaya men AuthGate, bnendahha lama ne5allas
  final Function() onDone;

  const SetupProfileScreen(this.onDone, {super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<SetupProfileScreen> createState() => _SetupProfileScreenState();
}

// El sho8l beta3 el shasha
class _SetupProfileScreenState extends State<SetupProfileScreen> {
  // Da mofta7 el form, beh bne3raf law kol el 5anat maktooba sa7
  final _formKey = GlobalKey<FormState>();
  // Controller le kol 5ana
  final nameController = TextEditingController();
  final phoneController = TextEditingController();
  final addressController = TextEditingController();
  // Bybda2 Customer l7ad ma el user yghayaro
  String role = 'Customer';

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    nameController.dispose();
    phoneController.dispose();
    addressController.dispose();
    super.dispose();
  }

  // Lama ndoos continue
  void save() {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_formKey.currentState!.validate()) {
      return;
    }
    // Ne3mel AppUser gedeed w ne7fazo fel database
    saveUser(
      AppUser(
        // .text = el kalam elly maktoob, trim() betsheel el masafat
        nameController.text.trim(),
        // El email gay men Firebase, mesh men el user, 3ashan yeb2a nafso
        FirebaseAuth.instance.currentUser?.email ?? '',
        role,
        phoneController.text.trim(),
        addressController.text.trim(),
      ),
    );
    // 2ool le AuthGate ye3eed el check, fa yefta7 el home. widget. = 7aga gaya
    // men el class elly fo2
    widget.onDone();
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    return AppPage(
      'Your profile',
      subtitle: 'Tell us who you are',
      step: 3,
      // bottomBar fadya = mafeesh zorar rogoo3
      bottomBar: const SizedBox(),
      [
        const SectionTitle('I am a'),
        // Zorareen: Customer aw Technician. El admin mesh hena 3ashan mafeesh
        // 7ad ye3mel nafso admin
        ChoiceRow(const ['Customer', 'Technician'], role, (value) {
          setState(() {
            // Ne7faz el e5teyar
            role = value;
          });
        }),
        const SizedBox(height: 16),
        // El 5anat
        Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              // El esm, lazem yetmely
              TextFormField(
                controller: nameController,
                decoration: const InputDecoration(labelText: 'Full name'),
                validator: checkRequired,
              ),
              const SizedBox(height: 16),
              // El telephone, e5teyary
              TextFormField(
                controller: phoneController,
                keyboardType: TextInputType.phone,
                decoration: const InputDecoration(
                  labelText: 'Phone (optional)',
                ),
              ),
              const SizedBox(height: 16),
              // El 3enwan, e5teyary
              TextFormField(
                controller: addressController,
                decoration: const InputDecoration(
                  labelText: 'Address (optional)',
                ),
              ),
              const SizedBox(height: 18),
              // Zorar el takmela
              ElevatedButton(onPressed: save, child: const Text('Continue')),
            ],
          ),
        ),
      ],
    );
  }
}
