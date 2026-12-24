// FR-15: the messages of the logged in user, newest first.
// El resayel beta3et el user elly da5el, el gedeed fo2
import 'package:flutter/material.dart';
import '../../core/data/app_data.dart';
import '../../core/widgets/app_widgets.dart';

// StatelessWidget ya3ni el shasha di sabta, mafehash 7aga betetghayar
class NotificationsList extends StatelessWidget {
  const NotificationsList({super.key});

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    // List fadya hanemlaha b el resayel
    List<Widget> items = [];
    // Benebda2 men a5er el list w nenzel (i--), 3ashan el gedeed yezhar el awel
    for (int i = notifications.length - 1; i >= 0; i--) {
      // Resayel el user da bas, mesh kol el nas
      if (notifications[i].user == currentUser) {
        items.add(
          ListTile(
            contentPadding: const EdgeInsets.all(4),
            leading: const IconBox(Icon(Icons.notifications_none)),
            title: Text(
              notifications[i].text,
              style: Theme.of(context).textTheme.bodyMedium,
            ),
          ),
        );
      }
    }
    // Mafeesh 7aga? E3red kalam badal shasha fadya
    if (items.isEmpty) {
      items.add(const BoxCard([Text('Nothing yet.')]));
    }
    // Kol el resayel ta7t ba3d
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: items,
    );
  }
}
