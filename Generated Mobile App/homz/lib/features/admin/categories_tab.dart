// FR-19: add, edit, remove and restore the service categories.
// Edaret el categories: zawwed, 3addel, sheel, w raga3
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/app_data.dart';
import '../../core/data/models.dart';
import '../../core/data/validators.dart';
import '../../core/widgets/app_widgets.dart';
import 'admin_logic.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class CategoriesTab extends StatefulWidget {
  const CategoriesTab({super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<CategoriesTab> createState() => _CategoriesTabState();
}

// El sho8l beta3 el tab
class _CategoriesTabState extends State<CategoriesTab> with LiveData {
  // Da mofta7 el form, beh bne3raf law kol el 5anat maktooba sa7
  final _formKey = GlobalKey<FormState>();
  final nameController = TextEditingController();
  final iconController = TextEditingController();
  // null = benzawwed gedeeda. Mesh null = ben3addel di
  ServiceCategory? editing; // null means we are adding a new category

  // Lama el shasha te2fel bnesheel el controllers, 3ashan manestahleksh memory
  // 3al fady
  @override
  void dispose() {
    nameController.dispose();
    iconController.dispose();
    super.dispose();
  }

  // Lama ndoos add aw save
  void save() {
    // Law fe 7aga ghalat fel form, n2af hena w mankammelsh
    if (!_formKey.currentState!.validate()) {
      return;
    }
    String icon = iconController.text.trim();
    // Mafeesh emoji? 7ot wa7ed gahez
    if (icon.isEmpty) {
      icon = '🔧';
    }
    // false = el esm mawgood 2abl keda
    if (!saveCategory(editing, nameController.text.trim(), icon)) {
      showMessage(context, 'This category already exists.');
      return;
    }
    setState(() {
      // Nerga3 le wad3 el edafa w nefaddy el 5anat
      editing = null;
      nameController.clear();
      iconController.clear();
    });
    showMessage(context, 'Category saved.');
  }

  // Put the values of the category in the form.
  // Lama ndoos 3ala category, bn7ot bayanatha fel 5anat
  void edit(ServiceCategory category) {
    setState(() {
      editing = category;
      nameController.text = category.name;
      iconController.text = category.icon;
    });
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    List<Widget> items = [
      // El 3enwan byetghayar: edafa aw ta3deel
      SectionTitle(editing == null ? 'New category' : 'Edit category'),
      Row(
        children: [
          Expanded(
            // 5anet el emoji
            child: TextField(
              controller: iconController,
              textAlign: TextAlign.center,
              decoration: const InputDecoration(hintText: '🔧'),
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            // 5anet el esm a3rad 3 marrat men el emoji
            flex: 3,
            child: TextFormField(
              controller: nameController,
              decoration: const InputDecoration(labelText: 'Name'),
              validator: checkRequired,
            ),
          ),
        ],
      ),
      const SizedBox(height: 10),
      // Nafs el zorar lel edafa w el ta3deel
      ElevatedButton(
        onPressed: save,
        child: Text(editing == null ? 'Add category' : 'Save category'),
      ),
      const SectionTitle('All categories'),
    ];

    // Card le kol category, 7atta elly metshala
    for (var category in categories) {
      items.add(
        InfoCard(
          EmojiBox(category.icon),
          category.name,
          category.active ? 'Tap to edit' : 'Removed',
          trailing: TextButton(
            onPressed: () {
              setState(() {
                // Mabnemsa7hash, bne5abbeeha bas. El talabat el 2adeema lessa
                // me7tagaha
                category.active = !category.active;
                saveCategoryDocument(category);
              });
            },
            child: Text(category.active ? 'Remove' : 'Restore'),
          ),
          onTap: () {
            // Ndoos 3al card = ta3deel
            edit(category);
          },
        ),
      );
    }
    // El form kolo ma3a el list
    return Form(
      key: _formKey,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: items,
      ),
    );
  }
}
