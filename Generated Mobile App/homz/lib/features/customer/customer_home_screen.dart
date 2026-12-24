// The main screen of the customer, with three tabs, settings and a + button.
// El shasha el asaseya lel customer: 3 tabs, settings, w zorar +
import 'package:flutter/material.dart';
import '../../core/data/database.dart';
import '../../core/data/app_data.dart';
import '../../core/theme/app_theme.dart';
import '../../core/widgets/app_widgets.dart';
import '../booking/bookings_tab.dart';
import '../profile/notifications_list.dart';
import '../profile/profile_form.dart';
import 'customer_logic.dart';
import 'new_request_screen.dart';
import 'request_screen.dart';

// StatefulWidget ya3ni el shasha di momken tetghayar w hya maftoo7a
class CustomerHomeScreen extends StatefulWidget {
  const CustomerHomeScreen({super.key});

  // Hena bnerbot el widget bel State beta3etha, el sho8l kolo ta7t
  @override
  State<CustomerHomeScreen> createState() => _CustomerHomeScreenState();
}

// El sho8l beta3 el shasha
class _CustomerHomeScreenState extends State<CustomerHomeScreen> with LiveData {
  // Raqam el tab: 0 home, 1 7ogozat, 2 resayel, 3 profile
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
    // 7asab el tab bne5tar el 3enwan w el kalam
    if (tab == 0) {
      items = buildHome();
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

    // El shakl beta3na, w ma3ah el bar elly ta7t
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
          Icons.home_outlined,
          Icons.calendar_today_outlined,
          Icons.notifications_none,
        ],
        const ['Home', 'Bookings', 'Alerts'],
        tab,
        // Lama ndoos 3ala tab, ne7faz raqamo w nersem tany
        (index) {
          setState(() {
            tab = index;
          });
        },
        // Zorar +: talab gedeed, w bnebda2 b awel category
        onAdd: () {
          if (activeCategories().isNotEmpty) {
            openScreen(NewRequestScreen(activeCategories()[0]));
          }
        },
      ),
    );
  }

  // Bte3mel kol el kalam beta3 el home
  List<Widget> buildHome() {
    List<Widget> items = [
      const SectionTitle('What needs fixing?'),
      buildCategories(),
      const SectionTitle('Open requests'),
    ];

    // El talabat elly lessa maftoo7a (men customer_logic)
    final openRequests = openRequestsOf(currentUser!);
    // Card le kol talab
    for (var request in openRequests) {
      items.add(
        InfoCard(
          EmojiBox(request.category.icon),
          request.description,
          '${request.dayText()} · quotations: ${request.quotations.length}',
          trailing: const Icon(Icons.chevron_right),
          onTap: () {
            // Ndoos 3aleh yefta7 el as3ar
            openScreen(RequestScreen(request));
          },
        ),
      );
    }
    // Mafeesh talabat? 2ool keda
    if (openRequests.isEmpty) {
      items.add(const BoxCard([Text('No open requests.')]));
    }

    // Card sensor el mayya (tagroba bas)
    items.add(
      InfoCard(
        const IconBox(Icon(Icons.water_drop_outlined)),
        'Simulate leak sensor',
        'Posts a plumbing request for you',
        onTap: () {
          setState(() {
            // reportLeak bte3mel el talab w traga3 el kalam elly nwarreeh
            showMessage(context, reportLeak(currentUser!));
          });
        },
      ),
    );

    // El technicians el ma2booleen, satr le kol wa7ed
    items.add(const SectionTitle('Technicians'));
    // null = kol el categories
    for (var technician in approvedTechnicians(null)) {
      items.add(
        InfoTile(
          Avatar(technician.name),
          technician.name,
          '${technician.category!.name} · ${ratingText(technician)}',
          trailing: const Icon(Icons.verified_outlined, color: greenColor),
        ),
      );
    }

    // Shar7 el app fe 3 5atawat
    items.add(const SectionTitle('How it works'));
    items.add(
      const InfoCard(
        IconBox(Text('1')),
        'Post a request',
        'Choose a category, describe the problem and pick a day.',
      ),
    );
    items.add(
      const InfoCard(
        IconBox(Text('2')),
        'Compare quotations',
        'Sort by price or rating and accept the one you like.',
      ),
    );
    items.add(
      const InfoCard(
        IconBox(Text('3')),
        'Track, pay, review',
        'Follow the booking until it is Completed, then pay by card.',
      ),
    );
    // Neraga3 el list lel build
    return items;
  }

  // FR-04: the categories, and how many technicians each one has.
  // El categories elly btet7arrak yemeen w shemal
  Widget buildCategories() {
    // Elly sha8aleen bas
    final list = activeCategories();
    // Lazem ne7added ertefa3 lel list elly bel 3ard
    return SizedBox(
      height: 132,
      // builder byersem wa7da wa7da, itemCount = 3adadhom
      child: ListView.builder(
        scrollDirection: Axis.horizontal,
        itemCount: list.length,
        itemBuilder: (context, index) {
          // El category raqam index
          final category = list[index];
          return TextButton(
            onPressed: () {
              // Ndoos 3aleha nefta7 talab gedeed w hya me5tara
              openScreen(NewRequestScreen(category));
            },
            child: Column(
              children: [
                // Dayra feeha soret sama w el emoji
                SkyCircle(category.icon, 72),
                const SizedBox(height: 6),
                // Esmaha
                Text(category.name),
                // Fe kam technician fel category di
                Text(
                  '${approvedTechnicians(category).length} available',
                  style: Theme.of(context).textTheme.bodySmall,
                ),
              ],
            ),
          );
        },
      ),
    );
  }
}
