// The main screen of the technician, with three tabs and settings.
// El shasha el asaseya lel technician: 3 tabs w settings
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/app_data.dart';
import '../../core/widgets/app_widgets.dart';
import '../booking/bookings_tab.dart';
import '../profile/notifications_list.dart';
import '../profile/profile_form.dart';
import 'send_quotation_screen.dart';
import 'technician_logic.dart';
import 'upload_id_form.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class TechnicianHomeScreen extends StatefulWidget {
  const TechnicianHomeScreen({super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<TechnicianHomeScreen> createState() => _TechnicianHomeScreenState();
}

// El sho8l beta3 el shasha
class _TechnicianHomeScreenState extends State<TechnicianHomeScreen> with LiveData {
  // 0 sho8l, 1 7ogozat, 2 resayel, 3 profile
  int tab = 0;

  // Opens a screen, waits until it closes, then refreshes this one.
  // Teftah ay shasha w lama te2fel te7addes di
  Future<void> openScreen(Widget screen) async {
    // push = efta7 shasha gedeeda fo2 di. await = estanna l7ad ma te2fel
    await Navigator.push(
      context,
      MaterialPageRoute(builder: (context) => screen),
    );
    // El data momken teb2a etghayaret, fa nersem el shasha tany
    setState(() {});
  }

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    // El 3enwan fo2: esm el user
    String title = currentUser!.name;
    List<Widget> items = [];
    // 7asab el tab bne5tar el kalam
    if (tab == 0) {
      items = buildJobs();
    } else if (tab == 1) {
      title = 'Bookings';
      items = [const BookingsTab()];
    } else if (tab == 2) {
      title = 'Alerts';
      // Men gher const 3ashan yet7addes
      items = [NotificationsList()];
    } else {
      title = 'Profile';
      items = [const ProfileForm()];
    }

    // Mafeesh onAdd hena, fa zorar + mesh byezhar
    return AppPage(
      title,
      items,
      // El soora betezhar fel home w fel profile bas
      picture: tab == 0 || tab == 3 ? Avatar(currentUser!.name, size: 84) : null,
      // El settings yefta7 el profile
      onSettings: () {
        setState(() {
          tab = 3;
        });
      },
      bottomBar: BottomBar(
        // Icon w kelma le kol tab, bel tarteeb
        const [
          Icons.work_outline,
          Icons.calendar_today_outlined,
          Icons.notifications_none,
        ],
        const ['Jobs', 'Bookings', 'Alerts'],
        tab,
        // Lama ndoos 3ala tab, ne7faz raqamo w nersem tany
        (index) {
          setState(() {
            tab = index;
          });
        },
      ),
    );
  }

  // El tab el awlany: el sho8l el mota7
  List<Widget> buildJobs() {
    final user = currentUser!;
    List<Widget> items = [
      // Card el technician: category, ta2yeemo, w 7alto
      InfoCard(
        EmojiBox(user.category?.icon ?? '🔧'),
        user.category?.name ?? 'No category yet',
        ratingText(user),
        trailing: StatusTag(user.approval),
      ),
    ];

    // Only approved technicians can see the jobs.
    // Mesh ma2bool? Warreeh form el beta2a bas
    if (user.approval != 'Approved') {
      items.add(UploadIdForm(() {
        setState(() {});
      }));
      // return hena = mankammelsh, fa el sho8l mayezharsh
      return items;
    }

    items.add(const SectionTitle('Jobs for you'));
    // El talabat elly tenasbo (men technician_logic)
    final jobs = jobsFor(user);
    // Card le kol talab
    for (var request in jobs) {
      items.add(
        InfoCard(
          EmojiBox(request.category.icon),
          request.description,
          '${request.dayText()} · quotations: ${request.quotations.length}',
          trailing: const Icon(Icons.chevron_right),
          onTap: () {
            // Ndoos nefta7 shashet el se3r
            openScreen(SendQuotationScreen(request));
          },
        ),
      );
    }
    // Mafeesh sho8l dilwa2ty
    if (jobs.isEmpty) {
      items.add(const BoxCard([Text('No open requests in your category.')]));
    }
    return items;
  }
}
