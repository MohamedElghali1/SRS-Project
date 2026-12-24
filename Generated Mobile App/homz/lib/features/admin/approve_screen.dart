// FR-18: look at the ID of a technician, then approve or reject.
// El admin byshoof soret el beta2a w y2bal aw yrfod
import 'package:flutter/material.dart';
import '../../core/data/models.dart';
import '../../core/widgets/app_widgets.dart';
import 'admin_logic.dart';

// StatelessWidget ya3ni el shasha di sabta, mafehash 7aga betetghayar
class ApproveScreen extends StatelessWidget {
  // El technician elly benrage3 beta2to
  final AppUser technician;

  const ApproveScreen(this.technician, {super.key});

  // Function wa7da lel zorareen, el far2 bas fe value
  void answer(BuildContext context, String value) {
    answerTechnician(technician, value);
    showMessage(context, '${technician.name}: $value');
    // Nerga3 lel shasha elly fatet
    Navigator.pop(context);
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    return AppPage('Check ID', picture: Avatar(technician.name, size: 84), [
      // Bayanat el technician
      BoxCard([
        ValueRow('Name', technician.name),
        ValueRow('Category', technician.category!.name),
        ValueRow('Phone', technician.phone),
      ]),
      // Soret el beta2a
      BoxCard([PhotoBox(technician.idPhoto)]),
      // El zorareen gamb ba3d, w Expanded by5allehom ad ba3d
      Row(
        children: [
          Expanded(
            child: OutlinedButton(
              onPressed: () {
                // Marfood
                answer(context, 'Rejected');
              },
              child: const Text('Reject'),
            ),
          ),
          const SizedBox(width: 10),
          Expanded(
            child: ElevatedButton(
              onPressed: () {
                // Ma2bool
                answer(context, 'Approved');
              },
              child: const Text('Approve'),
            ),
          ),
        ],
      ),
    ]);
  }
}
