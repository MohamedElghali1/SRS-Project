// The main screen of the administrator, with four tabs and settings.
// El shasha el asaseya lel admin: 4 tabs w settings
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/app_data.dart';
import '../../core/widgets/app_widgets.dart';
import '../booking/booking_card.dart';
import '../profile/profile_form.dart';
import 'admin_logic.dart';
import 'approve_screen.dart';
import 'categories_tab.dart';
import 'complaint_screen.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class AdminHomeScreen extends StatefulWidget {
  const AdminHomeScreen({super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<AdminHomeScreen> createState() => _AdminHomeScreenState();
}

// El sho8l beta3 el shasha
class _AdminHomeScreenState extends State<AdminHomeScreen> with LiveData {
  // 0 dashboard, 1 el nas, 2 shakawy, 3 categories, 4 profile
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
    String title = 'Dashboard';
    List<Widget> items = [];
    // 7asab el tab bne5tar el kalam
    if (tab == 0) {
      items = buildDashboard();
    } else if (tab == 1) {
      title = 'People';
      items = buildPeople();
    } else if (tab == 2) {
      title = 'Complaints';
      items = buildComplaints();
    } else if (tab == 3) {
      title = 'Categories';
      items = [const CategoriesTab()];
    } else {
      title = 'Profile';
      items = [const ProfileForm()];
    }

    // El shakl beta3na w el bar b 4 tabs
    return AppPage(
      title,
      items,
      // El soora fel profile bas
      picture: tab == 4 ? Avatar(currentUser!.name, size: 84) : null,
      // El settings yefta7 el profile
      onSettings: () {
        setState(() {
          tab = 4;
        });
      },
      bottomBar: BottomBar(
        // Icon w kelma le kol tab, bel tarteeb
        const [
          Icons.bar_chart,
          Icons.people_outline,
          Icons.report_outlined,
          Icons.category_outlined,
        ],
        const ['Stats', 'People', 'Issues', 'Types'],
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

  // 6 arqam w a5er el 7ogozat
  List<Widget> buildDashboard() {
    // El Map men admin_logic
    final stats = dashboardStats();
    List<String> names = [];
    // keys = el asamy bas, bn7ottohom fe list 3ashan ne3raf newsalohom bel
    // raqam
    for (var name in stats.keys) {
      names.add(name);
    }
    List<Widget> items = [
      SizedBox(
        height: 372,
        // GridView = moraba3at, 2 fe kol satr
        child: GridView.builder(
          padding: EdgeInsets.zero,
          gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
            crossAxisCount: 2,
            crossAxisSpacing: 10,
            mainAxisExtent: 124,
          ),
          itemCount: names.length,
          itemBuilder: (context, index) {
            // Card feeha raqam w esmo
            return Card(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  Text(
                    // Ngeeb el raqam men el Map b esmo
                    '${stats[names[index]]}',
                    style: Theme.of(context).textTheme.headlineLarge,
                  ),
                  Text(
                    names[index],
                    style: Theme.of(context).textTheme.bodySmall,
                  ),
                ],
              ),
            );
          },
        ),
      ),
      const SectionTitle('Recent bookings'),
    ];

    // The last five bookings, newest first.
    // Ne3ed 3ashan no2af 3and 5
    int count = 0;
    // El gedeed el awel
    for (int i = bookings.length - 1; i >= 0; i--) {
      if (count == 5) {
        // break = o5rog men el loop
        break;
      }
      items.add(BookingCard(bookings[i]));
      count++;
    }
    return items;
  }

  // Elly mestaneyeen el 2obool, w kol el users
  List<Widget> buildPeople() {
    List<Widget> items = [const SectionTitle('Waiting for approval')];
    final waiting = waitingTechnicians();
    // Card le kol technician mestanny
    for (var technician in waiting) {
      items.add(
        InfoCard(
          Avatar(technician.name),
          technician.name,
          technician.category!.name,
          trailing: const Icon(Icons.chevron_right),
          onTap: () {
            // Ndoos neshoof beta2to
            openScreen(ApproveScreen(technician));
          },
        ),
      );
    }
    if (waiting.isEmpty) {
      items.add(const BoxCard([Text('Nobody is waiting.')]));
    }

    // FR-20: suspend or reactivate an account.
    items.add(const SectionTitle('User accounts'));
    // Kol el accounts
    for (var user in users) {
      // El admin maywa22afsh nafso
      if (user.role == 'Administrator') {
        // continue = fawwet da w kammel elly ba3do
        continue;
      }
      items.add(
        InfoCard(
          Avatar(user.name),
          user.name,
          user.active ? user.role : '${user.role} · suspended',
          trailing: TextButton(
            onPressed: () {
              setState(() {
                // ! bte2leb: sha8al yeb2a waqef w el 3aks
                user.active = !user.active;
                saveUser(user);
              });
            },
            child: Text(user.active ? 'Suspend' : 'Reactivate'),
          ),
        ),
      );
    }
    return items;
  }

  // Kol el shakawy, el gedeed fo2
  List<Widget> buildComplaints() {
    List<Widget> items = [];
    for (int i = complaints.length - 1; i >= 0; i--) {
      final complaint = complaints[i];
      // Mafeesh 2arar = lessa maftoo7a
      final bool isOpen = complaint.decision.isEmpty;
      items.add(
        InfoCard(
          const IconBox(Icon(Icons.report_outlined)),
          complaint.text,
          'Booking #${complaint.booking.number}',
          trailing: StatusTag(isOpen ? 'Open' : 'Resolved'),
          onTap: () {
            // Ndoos nefta7ha w nrod
            openScreen(ComplaintScreen(complaint));
          },
        ),
      );
    }
    // Mafeesh shakawy
    if (items.isEmpty) {
      items.add(const BoxCard([Text('No complaints.')]));
    }
    return items;
  }
}
