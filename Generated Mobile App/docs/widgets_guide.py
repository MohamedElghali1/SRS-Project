"""Builds 'HOMZ Widgets Guide - <name>.pdf' for each member. Run: python widgets_guide.py (needs Edge)."""
import html, pathlib, re, subprocess, tempfile

DOCS = pathlib.Path(__file__).resolve().parent
LIB = DOCS.parent / "homz" / "lib"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

MEMBERS = {
    "Ali": ["main.dart", "app/", "features/auth/", "features/profile/profile_form.dart",
            "core/theme/", "core/widgets/", "core/data/validators.dart"],
    "Ghali": ["features/customer/", "features/booking/"],
    "Mostafa": ["features/admin/", "features/technician/", "features/profile/notifications_list.dart",
                "core/data/app_data.dart", "core/data/database.dart",
                "core/data/models.dart"],
}

# The questions the lecturer is most likely to ask: (question, answer, what to find in the code)
BASICS = [
    ("What is a widget?",
     "A widget is one piece of the screen: a text, a button, a row, even a whole page. In Flutter everything you see "
     "is a widget, and widgets are put inside each other to make a tree.",
     r"extends (Stateless|Stateful)Widget"),
    ("What is a StatelessWidget and why do we use it?",
     "A widget with no data of its own that changes. It only draws what it is given. We use it for parts that just "
     "show something, such as a card or a title, because it is simpler and can be reused.",
     r"extends StatelessWidget"),
    ("What is a StatefulWidget and why do we use it?",
     "A widget whose data can change while it is on the screen, such as a selected tab, a counter or typed input. We "
     "use it when the screen must redraw after the user does something.",
     r"extends StatefulWidget"),
    ("Why does a StatefulWidget have two classes?",
     "The widget class cannot change; Flutter may create it again at any time. The State class stays alive and keeps "
     "the data. createState() connects the two.",
     r"createState\(\)"),
    ("What does setState() do?",
     "It tells Flutter that the data changed, so build() runs again and the screen shows the new values. If you change "
     "a variable without setState(), the screen does not update.",
     r"setState\("),
    ("What is build()?",
     "The method that returns the widgets to draw. Flutter calls it the first time and again after every setState().",
     r"Widget build\("),
    ("What is dispose() and why do we need it?",
     "It runs when the screen is removed for good. We close the text controllers there to free memory.",
     r"void dispose\(\)"),
    ("What is the difference between StatelessWidget and StatefulWidget?",
     "Stateless: no changing data, only a build() method. Stateful: has a State object with data, setState() and a "
     "life cycle (created, built, rebuilt, disposed).",
     r"extends StatefulWidget"),
    ("Where is the data saved, and how do the screens update?",
     "In Cloud Firestore, so all phones share it. database.dart listens to Firestore and copies the data into the lists. "
     "When data changes it raises dataChanged, and every screen that uses LiveData calls setState() by itself.",
     r"with LiveData"),
]

# name: (what it is, why we use it)
WIDGETS = {
    "MaterialApp": ("The root of the app.", "Gives the app the Material design, the theme and the first screen."),
    "ThemeData": ("The colours and styles of the whole app.", "We set a style once instead of on every widget."),
    "Scaffold": ("The basic layout of a page: body, top bar, bottom bar.", "Gives each page a standard structure."),
    "SafeArea": ("Adds space around the notch and status bar.", "So nothing is hidden on a real phone."),
    "Column": ("Puts widgets under each other.", "For vertical layouts."),
    "Row": ("Puts widgets next to each other.", "For horizontal layouts."),
    "Expanded": ("Takes the space that is left in a Row or Column.", "Shares the space and prevents overflow."),
    "Container": ("A box with size, colour, margin and decoration.", "To style and space one part of the screen."),
    "Padding": ("Adds space inside, around its child.", "So content does not touch the edges."),
    "SizedBox": ("A box with a fixed width or height.", "Mostly to leave a gap between two widgets."),
    "Center": ("Puts its child in the middle.", "For centring content."),
    "Stack": ("Puts widgets on top of each other.", "To draw something over a picture or another widget."),
    "Positioned": ("Places a child at an exact spot inside a Stack.", "To choose where the top layer goes."),
    "ListView": ("A list that scrolls.", "When the items may not fit on the screen. .builder makes only the visible ones."),
    "GridView": ("A scrolling grid.", "To show items in columns."),
    "ListTile": ("A ready row with icon, title and subtitle.", "Quick, consistent list items."),
    "Card": ("A raised box with rounded corners.", "To group related information."),
    "Text": ("Shows text.", "For every label and message."),
    "Icon": ("Shows a symbol.", "To make actions easy to recognise."),
    "Image": ("Shows a picture.", "For photos and maps."),
    "CircleAvatar": ("A circle with a letter or picture.", "To show a person."),
    "TextField": ("A box the user types in.", "For input that needs no checking."),
    "TextFormField": ("A TextField that works inside a Form.", "It has a validator that checks the input."),
    "Form": ("Groups the input fields.", "All fields are checked together with one call."),
    "GlobalKey": ("A key that reaches a widget's state from outside.", "We call the form's validate() through it."),
    "TextEditingController": ("Holds the text of a field.", "To read, set or clear what the user typed."),
    "ElevatedButton": ("A filled button.", "For the main action."),
    "OutlinedButton": ("A button with a border.", "For a second, less important action."),
    "TextButton": ("A button with no box.", "For small actions and links."),
    "IconButton": ("A button that is only an icon.", "For actions such as plus, minus or a star."),
    "Navigator": ("Manages the stack of screens.", "push opens a screen, pop goes back."),
    "MaterialPageRoute": ("Describes the screen to open.", "Navigator.push needs it; it also animates the change."),
    "StreamBuilder": ("Rebuilds when new data arrives from a stream.", "To react to login and logout without setState."),
    "CircularProgressIndicator": ("A spinning circle.", "To show the user that the app is waiting."),
    "SnackBar": ("A short message at the bottom.", "To tell the user what happened."),
    "Theme": ("Theme.of(context) reads the app theme.", "So text styles stay the same everywhere."),
}

# Screen by screen: (title, screenshot, [(what you see, file, pattern of the code that does it)])
C, B, A, T, U = "features/customer/", "features/booking/", "features/admin/", "features/technician/", "features/auth/"
SCREENS = {
    "Ali": [
        ("Welcome", "welcome", [
            ("Sign in button", U + "welcome_screen.dart", r"ElevatedButton\("),
            ("Create account button", U + "welcome_screen.dart", r"OutlinedButton\("),
            ("How a screen is opened", U + "welcome_screen.dart", r"void openScreen")]),
        ("Sign in", "login", [
            ("Email and password fields", U + "login_screen.dart", r"Widget buildFields"),
            ("Sign in button: what it runs", U + "login_screen.dart", r"Future<void> login\(\)"),
            ("Demo account cards", U + "login_screen.dart", r"InfoCard\("),
            ("Demo card: what it runs", U + "login_screen.dart", r"Future<void> openDemo")]),
        ("Create account", "register", [
            ("The three fields", U + "register_screen.dart", r"labelText: 'Email'"),
            ("Continue button: what it runs", U + "register_screen.dart", r"Future<void> register\(\)")]),
        ("Verify email", "verify", [
            ("I verified my email", U + "verify_email_screen.dart", r"Future<void> checkVerified"),
            ("Send the link again", U + "verify_email_screen.dart", r"Future<void> sendAgain")]),
        ("Set up profile", "setup", [
            ("Customer / Technician choice", U + "setup_profile_screen.dart", r"ChoiceRow\("),
            ("Continue button: what it runs", U + "setup_profile_screen.dart", r"void save\(\)")]),
        ("Account suspended", "suspended", [
            ("Log out button", U + "suspended_screen.dart", r"ElevatedButton\(")]),
        ("Profile", "profile", [
            ("The details fields", "features/profile/profile_form.dart", r"labelText: 'Full name'"),
            ("Save button: what it runs", "features/profile/profile_form.dart", r"void save\(\)")]),
    ],
    "Ghali": [
        ("Customer home", "home", [
            ("Category circles", C + "customer_home_screen.dart", r"child: ListView\.builder"),
            ("Open request cards", C + "customer_home_screen.dart", r"for \(var request in openRequests\)"),
            ("Simulate leak sensor", C + "customer_logic.dart", r"String reportLeak"),
            ("Technicians list", C + "customer_home_screen.dart", r"for \(var technician in approvedTechnicians"),
            ("Bottom bar (tabs)", C + "customer_home_screen.dart", r"bottomBar: BottomBar")]),
        ("New request", "new_request", [
            ("Category buttons", C + "new_request_screen.dart", r"ChoiceRow\("),
            ("Problem field", C + "new_request_screen.dart", r"TextFormField\("),
            ("The - and + day counter", C + "new_request_screen.dart", r"IconButton\("),
            ("Post request: what it runs", C + "new_request_screen.dart", r"void post\(\)"),
            ("Saving and notifying", C + "customer_logic.dart", r"void postRequest")]),
        ("Your request (compare quotations)", "compare", [
            ("Request details card", C + "request_details.dart", r"return Column"),
            ("Price / Rating buttons", C + "request_screen.dart", r"ChoiceRow\("),
            ("How the sorting works", C + "customer_logic.dart", r"for \(int i = 0"),
            ("One quotation card", C + "request_screen.dart", r"Widget buildQuotation"),
            ("Accept: creates the booking", C + "customer_logic.dart", r"Booking acceptQuotation")]),
        ("Bookings", "bookings", [
            ("The list", B + "bookings_tab.dart", r"for \(var booking in bookingsOf"),
            ("Which bookings are mine", B + "booking_logic.dart", r"List<Booking> bookingsOf"),
            ("The coloured status", B + "booking_card.dart", r"return InfoTile")]),
        ("Booking, customer", "booking_customer", [
            ("The four steps", B + "booking_screen.dart", r"for \(var step in bookingSteps\)"),
            ("Cancel booking button", B + "booking_screen.dart", r"OutlinedButton\("),
            ("What cancel does", B + "booking_logic.dart", r"void cancelBooking"),
            ("Customer, technician and total", B + "booking_screen.dart", r"Widget buildDetails")]),
        ("Booking, technician", "booking_tech", [
            ("Mark as On the Way button", B + "booking_screen.dart", r"ElevatedButton\("),
            ("Moving to the next step", B + "booking_logic.dart", r"void advanceBooking")]),
        ("Booking, payment", "booking_pay", [
            ("Card form", B + "booking_screen.dart", r"Widget buildPayment"),
            ("Pay button: what it runs", B + "booking_screen.dart", r"void pay\(\)"),
            ("The simulated payment", B + "booking_logic.dart", r"bool payBooking")]),
        ("Booking, review", "booking_review", [
            ("The five stars", B + "booking_screen.dart", r"for \(int i = 1"),
            ("Send review", B + "booking_screen.dart", r"void review\(\)")]),
        ("Booking, complaint", "booking_complaint", [
            ("Chat bubbles", B + "booking_screen.dart", r"for \(var complaint in complaints\)"),
            ("Send complaint", B + "booking_screen.dart", r"void complain\(\)")]),
    ],
    "Mostafa": [
        ("Technician jobs", "tech_jobs", [
            ("My card with the status", T + "technician_home_screen.dart", r"InfoCard\("),
            ("Jobs for you", T + "technician_home_screen.dart", r"SectionTitle\('Jobs for you'\)"),
            ("Bottom bar (tabs)", T + "technician_home_screen.dart", r"bottomBar: BottomBar")]),
        ("Send your ID", "tech_id", [
            ("Category buttons", T + "upload_id_form.dart", r"ChoiceRow\("),
            ("Send ID: what it runs", T + "upload_id_form.dart", r"void upload\(\)"),
            ("Saving the ID", T + "technician_logic.dart", r"\buploadId\(")]),
        ("Send a quotation", "quotation", [
            ("Price and note fields", T + "send_quotation_screen.dart", r"TextFormField\("),
            ("Send button: what it runs", T + "send_quotation_screen.dart", r"void send\(\)"),
            ("Saving the quotation", T + "technician_logic.dart", r"\bsendQuotation\(")]),
        ("Admin dashboard", "dashboard", [
            ("The six number boxes", A + "admin_home_screen.dart", r"child: GridView\.builder"),
            ("Recent bookings", A + "admin_home_screen.dart", r"items\.add\(BookingCard")]),
        ("People", "people", [
            ("Waiting and accounts lists", A + "admin_home_screen.dart", r"List<Widget> buildPeople"),
            ("Suspend / Reactivate button", A + "admin_home_screen.dart", r"trailing: TextButton")]),
        ("Check ID", "check_id", [
            ("ID photo", A + "approve_screen.dart", r"PhotoBox\("),
            ("Reject and Approve", A + "approve_screen.dart", r"child: OutlinedButton"),
            ("What the answer does", A + "admin_logic.dart", r"\banswerTechnician\(")]),
        ("Complaints", "complaints", [
            ("The list", A + "admin_home_screen.dart", r"List<Widget> buildComplaints")]),
        ("One complaint", "complaint", [
            ("Resolve button: what it runs", A + "complaint_screen.dart", r"void resolve\(\)"),
            ("Saving the decision", A + "admin_logic.dart", r"\bresolveComplaint\(")]),
        ("Categories", "categories", [
            ("Add category: what it runs", A + "categories_tab.dart", r"void save\(\)"),
            ("Tap to edit", A + "categories_tab.dart", r"void edit\("),
            ("Remove / Restore button", A + "categories_tab.dart", r"trailing: TextButton")]),
        ("Alerts", "alerts", [
            ("The notifications list", "features/profile/notifications_list.dart", r"Widget build\(")]),
    ],
}


def block(name, pattern, limit=16):
    """The whole statement or function that starts at the first matching line."""
    hit = find([name], pattern)
    assert hit, f"not found: {pattern} in {name}"
    lines, start = files[name], hit[1] - 1
    depth, end, opened = 0, start, False
    for end in range(start, len(lines)):
        code = lines[end].split("//")[0]
        depth += sum(code.count(c) for c in "([{") - sum(code.count(c) for c in ")]}")
        opened = opened or any(c in code for c in "([{")
        if opened and depth <= 0:
            break
    body = lines[start:end + 1]
    indent = min(len(x) - len(x.lstrip()) for x in body if x.strip())
    text = "\n".join(x[indent:] for x in body[:limit]) + ("\n..." if len(body) > limit else "")
    return f"<pre><small>{name.split('/')[-1]}, line {hit[1]}</small>\n{html.escape(text)}</pre>"


# The same answers in Franco, like the code comments.
FRANCO_BASICS = [
    "El widget howa ay 7eta fel shasha: kalam, zorar, saf, aw shasha kamla. Kol 7aga fel Flutter widget, w el widgets bet7ot gowa ba3d w te3mel tree.",
    "Widget mafehash data betetghayar. Btersem elly bnedeehalha bas. Bnesta5demha lel 7agat elly bte3red bas, zay card aw 3enwan, 3ashan abSat w nesta5demha tany.",
    "Widget el data beta3etha momken tetghayar w hya 3al shasha, zay el tab elly me5tareeno aw 3addad aw kalam maktoob. Bnesta5demha lama el shasha lazem tetersem tany ba3d ma el user ye3mel 7aga.",
    "El widget class mabyetghayarsh, w Flutter momken te3melo tany fe ay wa2t. El State class bye3eesh w yeshil el data. createState() byerbot el etneen.",
    "Bte2ool le Flutter en el data etghayaret, fa build() teshta8al tany w el shasha tewarri el 2eeam el gedeeda. Law ghayart variable men gher setState(), el shasha mesh hatet7addes.",
    "El function elly betraga3 el widgets elly hatetersem. Flutter bynadeeha awel marra w ba3d kol setState().",
    "Beteshta8al lama el shasha tetshal khales. Bnesheel feeha el text controllers 3ashan manestahleksh memory.",
    "Stateless: mafeesh data betetghayar, feeha build() bas. Stateful: 3andaha State object feeh data w setState() w life cycle (tet3emel, tetersem, tetersem tany, tetshal).",
    "El data fe Cloud Firestore, fa kol el mobiles shayfeen nafs el 7aga. database.dart byesma3 le Firestore w yemla el lists. Lama 7aga tetghayar, dataChanged yezeed, w kol shasha feeha LiveData te3mel setState() lewa7daha.",
]

FRANCO_WIDGETS = {
    "MaterialApp": "Bedayet el app. Beteddy el app shakl Material w el theme w awel shasha.",
    "ThemeData": "Alwan w shakl el app kolo. Bnektob el style marra wa7da badal kol widget.",
    "Scaffold": "Haykal el shasha: el nos w el bar elly fo2 w elly ta7t.",
    "SafeArea": "Bteseeb masafa lel notch w el status bar, 3ashan mafeesh 7aga tet5abba fel mobile.",
    "Column": "Bet7ot el widgets ta7t ba3d (ra2sy).",
    "Row": "Bet7ot el widgets gamb ba3d (ofo2y).",
    "Expanded": "Bta5od el makan elly fadel fel Row aw Column, w btemna3 el overflow.",
    "Container": "Sandoo2 leeh 7agm w loon w margin, 3ashan nzabbat shakl 7eta men el shasha.",
    "Padding": "Masafa gowa 7awalein el widget, 3ashan el kalam mayelzaqsh fel 7arf.",
    "SizedBox": "Sandoo2 b 3ard aw ertefa3 sabet. Ghaleban 3ashan neseeb masafa been 7agteen.",
    "Center": "Bet7ot el widget fel nos.",
    "Stack": "Bet7ot widgets fo2 ba3d, zay 7aga fo2 soora.",
    "Positioned": "Bet7added makan el widget belzabt gowa el Stack.",
    "ListView": "List bet-scroll. .builder byersem el 3anaser elly bayna bas.",
    "GridView": "Grid bet-scroll, bet3red el 7agat fe 3awameed.",
    "ListTile": "Satr gahez feeh icon w 3enwan w kalam so8ayar.",
    "Card": "Sandoo2 marfoo3 b zawaya medawara, byegma3 el ma3loomat elly ma3 ba3d.",
    "Text": "Bye3red kalam.",
    "Icon": "Bye3red rasma so8ayara (ramz), 3ashan el zorar yeb2a mafhoom.",
    "Image": "Bye3red soora.",
    "CircleAvatar": "Dayra feeha 7arf aw soora, lel ashkhas.",
    "TextField": "5ana el user byekteb feeha, men gher validation.",
    "TextFormField": "TextField gowa Form, leeh validator byet2aked men el kalam.",
    "Form": "Byegma3 el 5anat, w nefta7ashom kollohom marra wa7da.",
    "GlobalKey": "Mofta7 newsal beh lel state men barra. Beh bnenady validate() beta3 el form.",
    "TextEditingController": "Byemsek el kalam beta3 el 5ana, 3ashan ne2rah aw nekteb aw nemsa7.",
    "ElevatedButton": "Zorar malyan, lel 7aga el asasya.",
    "OutlinedButton": "Zorar b brwaz, lel 7aga el tanya.",
    "TextButton": "Zorar men gher sandoo2, lel 7agat el so8ayara.",
    "IconButton": "Zorar icon bas, zay + w - w el negoom.",
    "Navigator": "Bydeer el shashat fo2 ba3d. push yefta7 shasha, pop yerga3.",
    "MaterialPageRoute": "Bywasaf el shasha elly hanefta7ha. Navigator.push me7tagha.",
    "StreamBuilder": "Byersem tany lama data gedeeda tegy men stream, zay el login w el logout.",
    "CircularProgressIndicator": "Dayra betlef, ya3ni estanna.",
    "SnackBar": "Resala so8ayara ta7t bet2ool lel user 7asal eh.",
    "Theme": "Theme.of(context) bye2ra el theme, 3ashan el styles teb2a wa7da fe kol 7eta.",
}

# The database file: (title, what it does, the same in Franco, pattern)
DATABASE = [
    ("Redraw the screens", "A mixin added to a State. It listens to dataChanged and calls setState(), and stops listening in dispose().",
     "Mixin bet7otto 3ala el State. Byesma3 dataChanged w ye3mel setState(), w yeb2a yebattal fel dispose().", r"mixin LiveData"),
    ("Start reading", "After login it reads the user's profile first, because the role decides what else may be read.",
     "Ba3d el login bye2ra el profile el awel, 3ashan el role hya elly bet7added ne2ra eh tany.", r"void startDatabase"),
    ("Listen to the collections", "Opens one listener for each collection. Only the admin sees everybody's complaints and IDs.",
     "Listener le kol collection. El admin bas elly byshoof shakawy w IDs el nas kollaha.", r"void _listenToAll"),
    ("One listener", "snapshots() is a stream: Firestore sends the documents again every time they change.",
     "snapshots() stream: Firestore byeb3at el documents tany kol ma tetghayar.", r"void _listen\(String"),
    ("Documents to objects", "Turns the Firestore documents into the objects and lists that the screens read.",
     "Bey7awel documents el Firestore le objects w lists el shashat bte2raha.", r"void _rebuild\(\)"),
    ("Writing", "Writes do not wait for the server, so the app stays fast. A refused write shows a message.",
     "El ketaba mabtestannash el server, fa el app yeb2a saree3. Law etrafadet bet-tla3 resala.", r"void _write\("),
    ("Saving a booking", "set() writes one document. The booking has the same id as its request.",
     "set() byekteb document wa7ed. El booking leeh nafs id el request.", r"void saveBooking"),
    ("Log out", "Cancels all listeners and empties the lists, so the next user sees nothing of the previous one.",
     "Bey2fel kol el listeners w yefaddy el lists, 3ashan el user elly ba3do mayshofsh 7aga.", r"void stopDatabase"),
]

CSS = """<meta charset="utf-8"><style>
@page{size:A4;margin:16mm}body{font:11pt 'Segoe UI',sans-serif;color:#222}h1{font-size:22pt;margin:0 0 4px}
h2{margin:22px 0 8px;font-size:15pt}.q{border:1px solid #ddd;border-radius:8px;padding:10px 14px;margin:8px 0;
break-inside:avoid}.q b{font-size:12pt}p{margin:5px 0}code,pre{font:9pt Consolas,monospace}
pre{background:#f4f4f6;padding:6px 8px;border-radius:5px;margin:6px 0 0;white-space:pre-wrap}
small{color:#666}.f{color:#2e6b3f}.screen{break-before:page;display:flex;gap:14px;align-items:flex-start}.screen img{width:56mm;border:1px solid #ccc;border-radius:10px}.screen div{flex:1;min-width:0}.screen b{display:block;margin-top:10px}</style>"""

files = {p.relative_to(LIB).as_posix(): p.read_text(encoding="utf-8").splitlines() for p in sorted(LIB.rglob("*.dart"))}


def find(names, pattern):
    """First code line (not a comment) that matches: (file, line number, text)."""
    for name in names:
        for number, line in enumerate(files[name], 1):
            if not line.strip().startswith(("//", "import ")) and re.search(pattern, line):
                return name, number, line.strip()


def where(mine, pattern):
    hit = find(mine, pattern)
    note = "In your code"
    if not hit:
        hit, note = find(files, pattern), "In a teammate's code"
    if not hit:
        return ""
    return f"<pre><small>{note}: {hit[0]}, line {hit[1]}</small>\n{html.escape(hit[2])}</pre>"


def card(title, body, code):
    return f'<div class="q"><b>{title}</b>{body}{code}</div>'


for member, prefixes in MEMBERS.items():
    mine = [n for n in files if any(n == p or (p.endswith("/") and n.startswith(p)) for p in prefixes)]
    out = [CSS, f"<h1>HOMZ widgets guide: {member}</h1><p>The components in your part, and why we use each one.</p>",
           "<h2>Questions to know first</h2>"]
    out += [card(q, f'<p>{a}</p><p class="f">{f}</p>', where(mine, pattern)) for (q, a, pattern), f in zip(BASICS, FRANCO_BASICS, strict=True)]

    out.append("<h2>Flutter widgets and classes in your files</h2>")
    for name, (what, why) in WIDGETS.items():
        pattern = rf"\b{name}\b(\.\w+)?\s*(<\w+>)?[(.]"
        if find(mine, pattern):
            out.append(card(name, f"<p><i>What:</i> {what}<br><i>Why:</i> {why}</p><p class='f'>{FRANCO_WIDGETS[name]}</p>", where(mine, pattern)))

    out.append("<h2>Our own widgets that you use</h2><p>We wrote these once in core/widgets and reuse them, so screens "
               "look the same and the code is shorter.</p>")
    lines = files["core/widgets/app_widgets.dart"]
    for i, line in enumerate(lines):
        match = re.match(r"class (\w+) extends (\w+)", line)
        if not match or not find(mine, rf"\b{match[1]}\("):
            continue
        comment, j = [], i - 1
        while j >= 0 and lines[j].startswith("//"):
            comment.insert(0, lines[j].lstrip("/ "))
            j -= 1
        # The first comment lines are English, the last one is our Arabic note.
        english = " ".join(comment[:-1] or comment)
        out.append(card(match[1], f"<p>{html.escape(english)} <small>({match[2]}, app_widgets.dart line {i + 1})</small></p>" + (f'<p class="f">{html.escape(comment[-1])}</p>' if len(comment) > 1 else ""),
                        where(mine, rf"(?<!class )(?<!const )\b{match[1]}\(|const {match[1]}\((?!this)")))

    if "core/data/database.dart" in mine:
        out.append("<h2>database.dart: saving the data in Cloud Firestore</h2>")
        out += [card(title, f'<p>{what}</p><p class="f">{franco}</p>', block("core/data/database.dart", pattern, 24))
                for title, what, franco, pattern in DATABASE]

    for title, shot, parts in SCREENS[member]:
        code = "".join(f"<b>{i}. {what}</b>{block(name, pattern)}" for i, (what, name, pattern) in enumerate(parts, 1))
        image = (DOCS / "screens" / f"{shot}.png").as_uri()
        out.append(f'<section class="screen"><img src="{image}"><div><h2 style="margin:0">{title}</h2>{code}</div></section>')

    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp) / "guide.html"
        page.write_text("".join(out), encoding="utf-8")
        pdf = DOCS / f"HOMZ Widgets Guide - {member}.pdf"
        subprocess.run([EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={tmp}/edge",
                        f"--print-to-pdf={pdf}", page.as_uri()], check=True, capture_output=True, timeout=120)
        print(pdf.name, pdf.stat().st_size)
