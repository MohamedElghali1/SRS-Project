// FR-03: edit the profile. FR-02: log out. Every role uses this tab.
// Ta3deel el profile w el 5oroog. El 3 anwa3 byesta3melo nafs el tab
import 'package:firebase_auth/firebase_auth.dart';
import '../../core/data/database.dart';
import 'package:flutter/material.dart';
import '../../core/data/app_data.dart';
import '../../core/data/validators.dart';
import '../../core/theme/app_theme.dart';
import '../../core/widgets/app_widgets.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class ProfileForm extends StatefulWidget {
  const ProfileForm({super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<ProfileForm> createState() => _ProfileFormState();
}

// El sho8l beta3 el tab
class _ProfileFormState extends State<ProfileForm> {
  // Da mofta7 el form, beh bne3raf law kol el 5anat maktooba sa7
  final _formKey = GlobalKey<FormState>();
  // ! = mota2akedeen en fe 7ad da5el
  final user = currentUser!;
  // El 5ana btebda2 bel 2eema el 2adeema, 3ashan el user y3addel bas
  final nameController = TextEditingController(text: currentUser!.name);
  final phoneController = TextEditingController(text: currentUser!.phone);
  final addressController = TextEditingController(text: currentUser!.address);

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    nameController.dispose();
    phoneController.dispose();
    addressController.dispose();
    super.dispose();
  }

  // Lama ndoos save
  void save() {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_formKey.currentState!.validate()) {
      return;
    }
    // Nghayar fe nafs el object elly fel list, fa kol el shashat tshoof el
    // gedeed
    setState(() {
      user.name = nameController.text.trim();
      user.phone = phoneController.text.trim();
      user.address = addressController.text.trim();
      saveUser(user);
    });
    // Ne2ool lel user en kolo tamam
    showMessage(context, 'Profile saved.');
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    return Form(
      key: _formKey,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          // No3 el user w emailo. Dol mabyet3addelosh
          BoxCard([
            ValueRow('Role', user.role),
            ValueRow('Email', user.email),
          ]),
          const SectionTitle('Details'),
          // El esm
          TextFormField(
            controller: nameController,
            decoration: const InputDecoration(labelText: 'Full name'),
            validator: checkRequired,
          ),
          const SizedBox(height: 16),
          // El telephone
          TextFormField(
            controller: phoneController,
            keyboardType: TextInputType.phone,
            decoration: const InputDecoration(labelText: 'Phone'),
          ),
          const SizedBox(height: 16),
          // El 3enwan
          TextFormField(
            controller: addressController,
            decoration: const InputDecoration(labelText: 'Address'),
          ),
          const SizedBox(height: 18),
          // Zorar el 7efz
          ElevatedButton(onPressed: save, child: const Text('Save')),
          const SizedBox(height: 14),
          // Satr el 5oroog bel a7mar
          ListTile(
            contentPadding: const EdgeInsets.all(4),
            leading: const IconBox(Icon(Icons.logout, color: redColor)),
            title: const Text('Log out', style: TextStyle(color: redColor)),
            onTap: () {
              // AuthGate haye7es w yefta7 el welcome lewa7do
              FirebaseAuth.instance.signOut();
            },
          ),
        ],
      ),
    );
  }
}
