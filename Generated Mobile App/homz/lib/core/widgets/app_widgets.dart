// Reusable widgets used by many screens.
// Widgets bnesta3melha fe kol 7etta, 3ashan mankararsh el code
import 'package:flutter/material.dart';
import '../theme/app_theme.dart';

// The soft shadow under the white round buttons and the bottom bar.
// Dell 5afeef, bnesta3melo fe kaza makan
const List<BoxShadow> softShadow = [
  BoxShadow(color: Colors.black12, blurRadius: 14),
];

// Shows a short message at the bottom of the screen.
// Resala so8ayara betezhar ta7t w te5tefy lewa7daha (SnackBar)
void showMessage(BuildContext context, String text) {
  ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(text)));
}

// The frame of every screen. With a bottomBar it is a main screen. Without
// one it has a back button. With a picture the title goes to the center.
// El shakl beta3 kol shasha: soora aw la2, 3enwan, w ta7to el kalam
class AppPage extends StatelessWidget {
  // El 7agat elly el shasha betab3atha lel widget da
  final String title;
  final List<Widget> children;
  // ? = e5teyary, momken mab3athosh
  final String? subtitle;
  final Widget? picture;
  final Widget? bottomBar;
  final Function()? onSettings;
  // 1, 2 aw 3 fe 5atawat el tasgeel. 0 ya3ni mafeesh 5atawat
  final int step;

  // {} = 7agat btetb3at bel esm
  const AppPage(
    this.title,
    this.children, {
    super.key,
    this.subtitle,
    this.picture,
    this.bottomBar,
    this.onSettings,
    this.step = 0,
  });

  // build hya elly betersem el shasha, w beteshta8al tany ma3 kol setState
  @override
  Widget build(BuildContext context) {
    final textTheme = Theme.of(context).textTheme;
    // Makan shareet el sa3a beta3 el phone
    final double top = MediaQuery.of(context).padding.top;
    // Fe soora aw subtitle? Yeb2a el 3enwan fel nos, zay shashat el tasgeel
    final bool isCenter = picture != null || subtitle != null;
    final align = isCenter ? TextAlign.center : TextAlign.start;

    // Nebny el shasha 7etta 7etta: soora, 3enwan, subtitle, w ba3dein el kalam
    List<Widget> items = [];
    if (picture != null) {
      items.add(Center(child: picture));
      items.add(const SizedBox(height: 14));
    }
    items.add(Text(title, textAlign: align, style: textTheme.titleLarge));
    if (subtitle != null) {
      items.add(const SizedBox(height: 6));
      items.add(
        Text(subtitle!, textAlign: align, style: textTheme.bodySmall),
      );
    }
    items.add(const SizedBox(height: 22));
    for (var child in children) {
      items.add(child);
    }

    // Scaffold = haykal el shasha
    return Scaffold(
      // Stack = 7agat fo2 ba3d: el kalam, w fo2eeh el zorar elly 3ayma
      body: Stack(
        children: [
          // ListView = el kalam byet7arrak fo2 w ta7t
          ListView(
            // Law fe zorar rogoo3 nseeb makan aktar fo2. 130 ta7t 3ashan el bar
            padding: EdgeInsets.fromLTRB(
              16,
              top + (bottomBar == null || step > 0 ? 80 : 24),
              16,
              130,
            ),
            children: items,
          ),
          // Positioned = makan mo3ayan. Hena fo2 3al shemal
          Positioned(
            left: 16,
            top: top + 12,
            child: bottomBar == null
                ? CircleButton(Icons.chevron_left, () {
                    // pop = e2fel el shasha di w erga3 lelly ablaha
                    Navigator.pop(context);
                  })
                : const SizedBox(),
          ),
          Positioned(
            right: 16,
            top: top + 12,
            child: onSettings == null
                ? const SizedBox()
                : CircleButton(Icons.settings_outlined, onSettings!),
          ),
          Positioned(
            left: 0,
            right: 0,
            top: top + 34,
            child: step == 0 ? const SizedBox() : Center(child: StepBar(step)),
          ),
          // El bar elly ta7t 5ales
          Positioned(
            left: 16,
            right: 16,
            bottom: 24,
            // ?? = law null esta3mel di. SizedBox fadya ya3ni mafeesh 7aga
            child: bottomBar ?? const SizedBox(),
          ),
        ],
      ),
    );
  }
}

// The small line that shows the sign up step, from 1 to 3.
// 5at so8ayar byetmely: tolt, toltein, kolo
class StepBar extends StatelessWidget {
  final int step;

  const StepBar(this.step, {super.key});

  @override
  Widget build(BuildContext context) {
    // Container ramady, w gowah wa7ed ghame2 3ardo 3ala 7asab el 5atwa
    return Container(
      width: 120,
      height: 4,
      color: softColor,
      alignment: Alignment.centerLeft,
      child: Container(width: 40.0 * step, height: 4, color: inkColor),
    );
  }
}

// A white round button with one icon.
// Zorar medawwar feeh icon wa7da
class CircleButton extends StatelessWidget {
  final IconData icon;
  // Elly byesta3mel el zorar howa elly y2ool ye7sal eh lama yetdas
  final Function() onPressed;

  const CircleButton(this.icon, this.onPressed, {super.key});

  @override
  Widget build(BuildContext context) {
    // BoxDecoration = el shakl: loon, dayra, dell
    return Container(
      decoration: const BoxDecoration(
        color: Colors.white,
        shape: BoxShape.circle,
        boxShadow: softShadow,
      ),
      // El zorar nafso
      child: IconButton(
        onPressed: onPressed,
        icon: Icon(icon, color: inkColor),
      ),
    );
  }
}

// The floating bar at the bottom. The + button shows only if onAdd is given.
// El bar el 3ayem ta7t
class BottomBar extends StatelessWidget {
  // El icon raqam 0 bta3 el kelma raqam 0, w hakaza
  final List<IconData> icons;
  final List<String> labels;
  // Anhy tab maftoo7a
  final int selected;
  // Bnraga3 raqam el tab elly etdasset
  final Function(int) onSelected;
  // 3and el customer bas. Law null zorar el + mesh hayezhar
  final Function()? onAdd;

  const BottomBar(
    this.icons,
    this.labels,
    this.selected,
    this.onSelected, {
    super.key,
    this.onAdd,
  });

  @override
  Widget build(BuildContext context) {
    // List fadya hanemlaha b zorar le kol tab
    List<Widget> buttons = [];
    // i = raqam el tab, bybda2 men 0
    for (int i = 0; i < icons.length; i++) {
      final bool isSelected = i == selected;
      buttons.add(
        // El tab el maftoo7a gowa sandoo2 abyad, w el ba2y men gher loon
        Container(
          width: 76,
          decoration: BoxDecoration(
            color: isSelected ? Colors.white : softColor,
            borderRadius: BorderRadius.circular(30),
            boxShadow: isSelected ? softShadow : null,
          ),
          child: TextButton(
            style: TextButton.styleFrom(
              foregroundColor: inkColor,
              padding: const EdgeInsets.all(8),
            ),
            onPressed: () {
              // 2ool lel shasha enno das 3ala el tab raqam i
              onSelected(i);
            },
            child: Column(
              children: [
                Icon(icons[i], size: 20),
                const SizedBox(height: 2),
                Text(labels[i], style: const TextStyle(fontSize: 11)),
              ],
            ),
          ),
        ),
      );
    }

    // spaceBetween = el tabs 3al shemal w el + 3al yemeen
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Container(
          padding: const EdgeInsets.all(4),
          decoration: BoxDecoration(
            color: softColor,
            borderRadius: BorderRadius.circular(34),
            boxShadow: softShadow,
          ),
          // Row = 7agat gamb ba3d
          child: Row(children: buttons),
        ),
        // Zorar el + bas law et3at. ! = mota2akedeen ennaha mesh null
        onAdd == null ? const SizedBox() : CircleButton(Icons.add, onAdd!),
      ],
    );
  }
}

// 3enwan so8ayar fo2 kol magmoo3a
class SectionTitle extends StatelessWidget {
  final String text;

  const SectionTitle(this.text, {super.key});

  @override
  Widget build(BuildContext context) {
    // Padding = masafa 7awaleen el kalam
    return Padding(
      padding: const EdgeInsets.fromLTRB(4, 14, 4, 12),
      child: Text(text, style: Theme.of(context).textTheme.titleMedium),
    );
  }
}

// A soft grey square behind an icon.
// Morabba3 ramady wara el icon
class IconBox extends StatelessWidget {
  final Widget child;

  const IconBox(this.child, {super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: 42,
      height: 42,
      decoration: BoxDecoration(
        color: softColor,
        borderRadius: BorderRadius.circular(10),
      ),
      child: Center(child: child),
    );
  }
}

// The same square with an emoji. Used for the categories in lists.
// Nafs el morabba3 bas b emoji
class EmojiBox extends StatelessWidget {
  final String emoji;

  const EmojiBox(this.emoji, {super.key});

  @override
  Widget build(BuildContext context) {
    return IconBox(Text(emoji, style: const TextStyle(fontSize: 21)));
  }
}

// One row: a picture, a title, a subtitle and an end widget.
// Satr wa7ed: soora, 3enwan, kalam, w 7aga fel a5er. Men gher card
class InfoTile extends StatelessWidget {
  final Widget leading;
  final String title;
  final String subtitle;
  // El etneen dol e5teyary
  final Widget? trailing;
  final Function()? onTap;

  const InfoTile(
    this.leading,
    this.title,
    this.subtitle, {
    super.key,
    this.trailing,
    this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    // ListTile = tarteeb gahez: soora 3al shemal, w el kalam, w el a5er
    return ListTile(
      contentPadding: const EdgeInsets.fromLTRB(14, 4, 14, 4),
      leading: leading,
      title: Text(
        title,
        // Satreen bel ketir, w law atwal yektob ...
        maxLines: 2,
        overflow: TextOverflow.ellipsis,
        style: Theme.of(context).textTheme.bodyMedium,
      ),
      subtitle: Text(subtitle, style: Theme.of(context).textTheme.bodySmall),
      // El 7aga elly 3al yemeen (sahm aw 7ala)
      trailing: trailing,
      // Ye7sal eh lama ndoos
      onTap: onTap,
    );
  }
}

// The same row inside a white card.
// Nafs el InfoTile bas gowa card abyad. Aktar widget mesta3mel
class InfoCard extends StatelessWidget {
  final Widget leading;
  final String title;
  final String subtitle;
  final Widget? trailing;
  final Function()? onTap;

  const InfoCard(
    this.leading,
    this.title,
    this.subtitle, {
    super.key,
    this.trailing,
    this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      child: InfoTile(
        leading,
        title,
        subtitle,
        trailing: trailing,
        onTap: onTap,
      ),
    );
  }
}

// A white card that holds any widgets in a column.
// Card abyad n7ot feeh ay 7agat ta7t ba3d
class BoxCard extends StatelessWidget {
  final List<Widget> children;

  const BoxCard(this.children, {super.key});

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        // Column = 7agat ta7t ba3d. stretch = b 3ard el card kolo
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: children,
        ),
      ),
    );
  }
}

// A line like a bill: the name on the left and the value on the right.
// Zay el fatoora: el esm 3al shemal w el 2eema 3al yemeen
class ValueRow extends StatelessWidget {
  final String label;
  final String value;

  const ValueRow(this.label, this.value, {super.key});

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(6),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(label, style: const TextStyle(color: mutedColor)),
          const SizedBox(width: 12),
          // Expanded = 5od kol el makan elly fadel
          Expanded(child: Text(value, textAlign: TextAlign.end)),
        ],
      ),
    );
  }
}

// The day and the address, next to a small map. The map is only a picture
// and does not show the real place.
// El yom w el 3enwan gamb soret map. El map soora bas, mesh makan 7a2i2y
class VisitCard extends StatelessWidget {
  final String day;
  final String address;

  const VisitCard(this.day, this.address, {super.key});

  @override
  Widget build(BuildContext context) {
    return BoxCard([
      Text('Visit', style: Theme.of(context).textTheme.titleMedium),
      const SizedBox(height: 12),
      Row(
        children: [
          Image.asset('assets/images/map.png', width: 96, height: 96),
          const SizedBox(width: 14),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(day, style: const TextStyle(color: greenColor)),
                const SizedBox(height: 6),
                Text(address),
              ],
            ),
          ),
        ],
      ),
    ]);
  }
}

// An emoji on a small sky, inside a purple ring. Used for the categories.
// Emoji 3ala soret sama gowa dayra banafsegy
class SkyCircle extends StatelessWidget {
  final String emoji;
  final double size;

  const SkyCircle(this.emoji, this.size, {super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: size,
      height: size,
      padding: const EdgeInsets.all(2),
      // 3 dawayer gowa ba3d: banafsegy, abyad, w ba3dein el sama
      decoration: const BoxDecoration(
        color: purpleColor,
        shape: BoxShape.circle,
      ),
      child: Container(
        padding: const EdgeInsets.all(3),
        decoration: const BoxDecoration(
          color: pageColor,
          shape: BoxShape.circle,
        ),
        // backgroundImage = el soora elly wara el emoji
        child: CircleAvatar(
          backgroundImage: const AssetImage('assets/images/sky.png'),
          child: Text(emoji, style: TextStyle(fontSize: size / 2.6)),
        ),
      ),
    );
  }
}

// A small colored label, for example "Completed".
// Kelma melawena zay Completed
class StatusTag extends StatelessWidget {
  final String text;

  const StatusTag(this.text, {super.key});

  @override
  Widget build(BuildContext context) {
    // El azra2 howa el asas. back = nafs el loon bas fate7, lel 5alfeya
    Color color = blueColor;
    Color back = const Color(0xFFE6EDF4);
    // 5ales kwayes = a5dar
    if (text == 'Completed' || text == 'Approved' || text == 'Resolved') {
      color = greenColor;
      back = const Color(0xFFE1EFE9);
      // Malghy aw marfood = a7mar
    } else if (text == 'Cancelled' || text == 'Rejected') {
      color = redColor;
      back = const Color(0xFFF8E6E5);
    }
    return Container(
      padding: const EdgeInsets.fromLTRB(12, 6, 12, 6),
      decoration: BoxDecoration(
        color: back,
        borderRadius: BorderRadius.circular(20),
      ),
      child: Text(
        text,
        style: TextStyle(
          fontWeight: FontWeight.w500,
          fontSize: 12,
          color: color,
        ),
      ),
    );
  }
}

// The first letter of a name inside a white circle.
// Awel 7arf men el esm gowa dayra beda
class Avatar extends StatelessWidget {
  final String name;
  final double size;

  const Avatar(this.name, {super.key, this.size = 42});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: size,
      height: size,
      padding: EdgeInsets.all(size / 14),
      decoration: const BoxDecoration(
        color: Colors.white,
        shape: BoxShape.circle,
        boxShadow: softShadow,
      ),
      child: CircleAvatar(
        backgroundColor: softColor,
        // name[0] = awel 7arf, el 3add bybda2 men 0
        child: Text(
          name[0],
          style: TextStyle(
            fontFamily: 'SourceSerif',
            fontSize: size / 2.4,
            color: inkColor,
          ),
        ),
      ),
    );
  }
}

// A message like a chat. Mine is dark on the right, the answer is grey.
// Zay el chat: kalamy ghame2 3al yemeen, w el rad ramady 3al shemal
class ChatBubble extends StatelessWidget {
  final String text;
  final bool isMine;

  const ChatBubble(this.text, this.isMine, {super.key});

  @override
  Widget build(BuildContext context) {
    // end = 3al yemeen, start = 3al shemal
    return Row(
      mainAxisAlignment: isMine
          ? MainAxisAlignment.end
          : MainAxisAlignment.start,
      children: [
        // Flexible = 5od 3ala 2ad el kalam, w law taweel enzel satr
        Flexible(
          child: Container(
            margin: const EdgeInsets.only(bottom: 10),
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: isMine ? inkColor : softColor,
              borderRadius: BorderRadius.circular(8),
            ),
            child: Text(
              text,
              style: TextStyle(color: isMine ? Colors.white : inkColor),
            ),
          ),
        ),
      ],
    );
  }
}

// Shows a sample image from the assets, or a photo from an internet link.
// Bteftah el soora 7asab no3ha
class PhotoBox extends StatelessWidget {
  final String link;

  const PhotoBox(this.link, {super.key});

  @override
  Widget build(BuildContext context) {
    // Law btebda2 b assets/ yeb2a soora men gowa el app
    if (link.startsWith('assets/')) {
      return Image.asset(link, height: 190, fit: BoxFit.contain);
    }
    // 8er keda yeb2a link men el net
    return Image.network(link, height: 190, fit: BoxFit.contain);
  }
}

// Lets the user pick one value from a list. Used for categories and roles.
// Zorar gamb ba3d, ben5tar menhom wa7ed
class ChoiceRow extends StatelessWidget {
  // Kol el e5teyarat
  final List<String> values;
  // El me5tar dilwa2ty
  final String selected;
  // Betraga3 elly et5tar lel shasha
  final Function(String) onSelected;

  const ChoiceRow(this.values, this.selected, this.onSelected, {super.key});

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      height: 44,
      // ListView.builder byersem wa7da wa7da 7asab el raqam
      child: ListView.builder(
        // Yet7arrak yemeen w shemal
        scrollDirection: Axis.horizontal,
        itemCount: values.length,
        itemBuilder: (context, index) {
          // Howa da el me5tar?
          final bool isSelected = values[index] == selected;
          return Padding(
            padding: const EdgeInsets.only(right: 8),
            child: ElevatedButton(
              style: ElevatedButton.styleFrom(
                // El me5tar ghame2 w el ba2y ramady
                backgroundColor: isSelected ? inkColor : softColor,
                foregroundColor: isSelected ? Colors.white : inkColor,
                elevation: 0,
                padding: const EdgeInsets.fromLTRB(18, 0, 18, 0),
              ),
              onPressed: () {
                // 2ool lel shasha e5tarna eh
                onSelected(values[index]);
              },
              child: Text(values[index]),
            ),
          );
        },
      ),
    );
  }
}
