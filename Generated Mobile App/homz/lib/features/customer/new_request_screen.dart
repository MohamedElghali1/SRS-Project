// FR-05: post a service request with a category, description, day and photo.
// Shashet talab gedeed: category, el moshkela, el yom, w soora
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/app_data.dart';
import '../../core/data/models.dart';
import '../../core/data/validators.dart';
import '../../core/widgets/app_widgets.dart';
import 'customer_logic.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class NewRequestScreen extends StatefulWidget {
  // El category elly das 3aleha fel home
  final ServiceCategory category; // the category that is selected first

  const NewRequestScreen(this.category, {super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<NewRequestScreen> createState() => _NewRequestScreenState();
}

// El sho8l beta3 el shasha
class _NewRequestScreenState extends State<NewRequestScreen> with LiveData {
  // Da mofta7 el form, beh bne3raf law kol el 5anat maktooba sa7
  final _formKey = GlobalKey<FormState>();
  final descriptionController = TextEditingController();
  // El 3enwan maktoob gahez men el profile
  final addressController = TextEditingController(text: currentUser!.address);
  final photoController = TextEditingController();
  // null = lessa maghayarsh el category
  ServiceCategory? selected;
  // 0 = enaharda
  int days = 0;

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    descriptionController.dispose();
    addressController.dispose();
    photoController.dispose();
    super.dispose();
  }

  // Lama ndoos post request
  void post() {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_formKey.currentState!.validate()) {
      return;
    }
    // Ne3mel el talab w neb3ato lel logic, hya elly bte7fazo w t2ool lel
    // technicians
    postRequest(
      ServiceRequest(
        currentUser!,
        // Law e5tar category gdeeda 5odha, law la2 5od el awlaneya
        selected ?? widget.category,
        descriptionController.text.trim(),
        addressController.text.trim(),
        days,
        photoController.text.trim(),
      ),
    );
    // Ne2ool enno tamam, w nerga3 lel home
    showMessage(context, 'Request posted. Technicians were notified.');
    Navigator.pop(context);
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    // El category el me5tara dilwa2ty
    final category = selected ?? widget.category;
    // ChoiceRow 3ayza asamy bas, fa bnelem el asamy
    List<String> names = [];
    for (var item in activeCategories()) {
      names.add(item.name);
    }

    return AppPage(
      'New request',
      subtitle: 'Tell us what is broken',
      picture: SkyCircle(category.icon, 84),
      [
        const SectionTitle('Category'),
        // Zorar le kol category
        ChoiceRow(names, category.name, (name) {
          // Bnraga3 men el esm lel object nafso
          setState(() {
            for (var item in activeCategories()) {
              if (item.name == name) {
                selected = item;
              }
            }
          });
        }),
        const SectionTitle('The problem'),
        // 5anat el talab
        Form(
          key: _formKey,
          child: Column(
            children: [
              // Eh el moshkela, 3 sotoor
              TextFormField(
                controller: descriptionController,
                maxLines: 3,
                decoration: const InputDecoration(
                  labelText: 'What needs fixing?',
                ),
                validator: checkRequired,
              ),
              const SizedBox(height: 16),
              // El 3enwan
              TextFormField(
                controller: addressController,
                decoration: const InputDecoration(labelText: 'Address'),
                validator: checkRequired,
              ),
              const SizedBox(height: 16),
              // Link el soora, e5teyary
              TextFormField(
                controller: photoController,
                decoration: InputDecoration(
                  labelText: 'Photo link (optional)',
                  // Zorar sample byektob soora gahza men el app
                  suffixIcon: TextButton(
                    onPressed: () {
                      photoController.text = 'assets/images/sample_leak.png';
                    },
                    child: const Text('Sample'),
                  ),
                ),
                validator: checkPhoto,
              ),
            ],
          ),
        ),
        const SectionTitle('Which day?'),
        // 3addad el ayam
        buildDayCounter(),
        const SizedBox(height: 8),
        // Zorar el nashr
        ElevatedButton(onPressed: post, child: const Text('Post request')),
      ],
    );
  }

  // The counter from the State lecture. It cannot go before today.
  // Nafs el counter beta3 el mo7adra: - w raqam w +
  Widget buildDayCounter() {
    // Bn7awel el raqam le kalam
    String text = 'In $days days';
    if (days == 0) {
      text = 'Today';
    } else if (days == 1) {
      text = 'Tomorrow';
    }
    // - 3al shemal, el kalam fel nos, + 3al yemeen
    return BoxCard([
      Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          IconButton(
            onPressed: () {
              // Mayenfa3sh nenzel 3an enaharda
              if (days > 0) {
                setState(() {
                  // -- = na22as wa7ed
                  days--;
                });
              }
            },
            icon: const Icon(Icons.remove),
          ),
          Text(text, style: Theme.of(context).textTheme.titleMedium),
          IconButton(
            onPressed: () {
              setState(() {
                // ++ = zawwed wa7ed
                days++;
              });
            },
            icon: const Icon(Icons.add),
          ),
        ],
      ),
    ]);
  }
}
