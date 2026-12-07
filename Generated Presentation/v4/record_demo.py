"""Records the app demo into demo.mp4: drives the real app in headless Edge on a temporary database.

    python "Generated Presentation\\v4\\record_demo.py"

Needs Django, websocket-client and imageio-ffmpeg.
"""
import atexit
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
from pathlib import Path
from wsgiref.simple_server import WSGIRequestHandler, make_server

import imageio_ffmpeg
import websocket

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
APP = HERE.parents[1] / 'Generated App'
sys.path.insert(0, str(APP))
os.environ['DJANGO_SETTINGS_MODULE'] = 'hmsp.settings'
import django  # noqa: E402
from django.conf import settings  # noqa: E402

TMP = Path(tempfile.mkdtemp())
settings.DATABASES['default']['NAME'] = TMP / 'demo.sqlite3'  # never the local demo database
django.setup()

from django.contrib.staticfiles.handlers import StaticFilesHandler  # noqa: E402
from django.core.management import call_command  # noqa: E402
from django.core.wsgi import get_wsgi_application  # noqa: E402

from market.seed import seed  # noqa: E402

EDGE = next(p for p in (r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
                        r'C:\Program Files\Microsoft\Edge\Application\msedge.exe') if os.path.exists(p))


class Quiet(WSGIRequestHandler):
    def log_message(self, *args):
        pass


call_command('migrate', verbosity=0)
seed()
server = make_server('127.0.0.1', 0, StaticFilesHandler(get_wsgi_application()), handler_class=Quiet)
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{server.server_port}'

edge = subprocess.Popen([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--remote-debugging-port=9333',
                         '--remote-allow-origins=*', f'--user-data-dir={TMP / "profile"}', 'about:blank'],
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
atexit.register(edge.terminate)
for _ in range(60):
    try:
        pages = json.load(urllib.request.urlopen('http://127.0.0.1:9333/json'))
        target = next(p for p in pages if p['type'] == 'page')
        break
    except (OSError, StopIteration):
        time.sleep(0.5)
ws = websocket.create_connection(target['webSocketDebuggerUrl'], timeout=60)
number = 0
frames = []  # (file, seconds on screen)
caption = ''


def send(method, **params):
    global number
    number += 1
    ws.send(json.dumps({'id': number, 'method': method, 'params': params}))
    while True:
        reply = json.loads(ws.recv())
        if reply.get('id') == number:
            assert 'error' not in reply, reply
            return reply['result']


def js(code):
    reply = send('Runtime.evaluate', expression=code, returnByValue=True)
    assert 'exceptionDetails' not in reply, (code, reply['exceptionDetails'])
    return reply['result'].get('value')


def loaded():
    for _ in range(100):
        time.sleep(0.1)
        if js('!window.__old && document.readyState === "complete"'):
            return
    raise TimeoutError


def frame(seconds):
    js('''(() => { let c = document.getElementById('cap');
        if (!c) { c = document.createElement('div'); c.id = 'cap'; document.body.appendChild(c);
          c.style.cssText = 'position:fixed;left:0;right:0;bottom:0;background:#001e00;color:#fff;font:600 24px sans-serif;'
            + 'padding:16px 32px;z-index:99;text-align:center'; document.body.style.paddingBottom = '90px'; }
        c.textContent = %s; })()''' % json.dumps(caption))
    file = TMP / f'f{len(frames):04}.png'
    file.write_bytes(base64.b64decode(send('Page.captureScreenshot', format='png')['data']))
    frames.append((file, seconds))


def say(text, seconds=2.5):
    global caption
    caption = text
    frame(seconds)


def go(path):
    js('window.__old = 1')
    send('Page.navigate', url=BASE + path)
    loaded()


def find(text, inside='body'):
    """JavaScript for the first link or button with this text."""
    return (f'[...document.querySelector({json.dumps(inside)}).querySelectorAll("a,button")]'
            f'.find(e => e.textContent.includes({json.dumps(text)}))')


def scroll(element):
    start = js('window.scrollY')
    end = js(f'(() => {{ const r = ({element}).getBoundingClientRect(); '
             'return Math.max(0, Math.min(document.documentElement.scrollHeight - innerHeight, '
             'scrollY + r.top - innerHeight / 2)) })()')
    if abs(end - start) > 5:
        for i in range(1, 13):
            js(f'window.scrollTo({{top: {start + (end - start) * i / 12}, behavior: "instant"}})')
            frame(0.05)


def click(element, navigates=True):
    scroll(element)
    js(f'({element}).style.outline = "5px solid #f59e0b"')
    frame(0.9)
    js(('window.__old = 1; ' if navigates else '') + f'{{ const e = {element}; e.style.outline = ""; e.click() }}')
    if navigates:
        loaded()
    frame(1.4)


def type_in(selector, text):
    element = f'document.querySelector({json.dumps(selector)})'
    scroll(element)
    js(f'{element}.value = ""')
    for end in range(3, len(text) + 3, 3):
        js(f'{element}.value = {json.dumps(text[:end])}')
        frame(0.06)
    frame(0.6)


def login(button):
    go('/login/')
    click(find(button, 'main'))


def logout():
    global caption
    caption = 'Log out'
    click(find('Log out'))


send('Emulation.setDeviceMetricsOverride', width=1280, height=720, deviceScaleFactor=1, mobile=False)

go('/')
say('HMSP: a marketplace for home maintenance', 3)
scroll('document.querySelector("#categories")')
say('Anyone can browse the service categories (FR-04)')

say('Log in as a customer (FR-02)', 0.5)
login('Customer')
say('The customer posts a service request (FR-05)')
click(find('Post a request'))
js('document.querySelector("#id_category").selectedIndex = 1')
type_in('#id_description', 'The bathroom tap keeps dripping all night.')
click(find('Post request', 'main'))
say('Approved plumbing technicians are notified (FR-06)')

say('Compare the quotations of another request (FR-08)', 0.5)
click(find('My jobs'))
click(find('Water is leaking'))
click(find('Rating', 'main'))
say('Accept one quotation: a booking is created (FR-09)', 1)
click('[...document.querySelectorAll("article")].find(a => a.textContent.includes("Omar")).querySelector("button")')
say('The booking starts as Booked (FR-11)')
logout()

say('Log in as the technician', 0.5)
login('Technician')
say('The technician sends a quotation (FR-07)', 1.5)
click(find('bathroom tap'))
type_in('input[name=price]', '180')
type_in('textarea[name=note]', 'I can come tomorrow morning.')
click(find('Send quotation', 'main'))
click(find('Find work'))
say('The technician updates the booking status (FR-10)', 1.5)
click('document.querySelector("a[href^=\'/booking/\']")')
BOOKING = js('location.pathname')
for status in ('On the Way', 'In Progress', 'Completed'):
    click(find(f'Mark as {status}'))
logout()

say('Back to the customer', 0.5)
login('Customer')
say('Both sides are notified of every change (FR-15)', 0.5)
click(find('Notifications'))
go(BOOKING)
say('Pay by card: the gateway can decline (FR-13)')
type_in('input[name=card]', '4000 0000 0000 0002')
click(find('Pay ', 'main'))
say('Declined. Try another card')
type_in('input[name=card]', '4242 4242 4242 4242')
click(find('Pay ', 'main'))
say('Payment approved')
say('Rate and review the technician (FR-14)', 1)
type_in('textarea[placeholder="How did it go?"]', 'Quick and tidy work.')
click(find('Send review', 'main'))
say('Send a complaint about the booking (FR-16)', 1)
click('document.querySelector("summary")', navigates=False)
type_in('textarea[placeholder="Describe the problem"]', 'The cabinet door was left loose.')
click(find('Send complaint', 'main'))
say('A leak sensor can post a plumbing request by itself (FR-22)', 1)
click(find('My jobs'))
click(find('Simulate leak sensor'))
frame(2)
logout()

say('Log in as the administrator', 0.5)
login('Administrator')
say('The administrator dashboard', 3)
say('Approve a technician after checking the ID (FR-18)', 1)
click(find('Approve', 'main'))
say('Resolve the complaint (FR-21)', 1)
type_in('input[name=decision]', 'The technician will return to fix the door.')
click(find('Resolve', 'main'))
scroll('document.querySelector("input[name=name]")')
say('Manage service categories (FR-19)', 3)
USERS = '[...document.querySelectorAll("h2")].find(h => h.textContent === "User accounts").nextElementSibling'
scroll(USERS)
say('Suspend and reactivate accounts (FR-20)', 1)
for action in ('Suspend', 'Reactivate'):
    click(find(action, 'main'))
    scroll(USERS)
    frame(2)

edge.terminate()
server.shutdown()
listing = TMP / 'frames.txt'
listing.write_text(''.join(f"file '{f.as_posix()}'\nduration {s}\n" for f, s in frames)
                   + f"file '{frames[-1][0].as_posix()}'\n", encoding='utf-8')
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0',
                '-i', str(listing), '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '23',
                '-movflags', '+faststart', str(HERE / 'demo.mp4')], check=True)
frames[len(frames) // 2][0].replace(HERE / 'demo_poster.png')
shutil.rmtree(TMP, ignore_errors=True)
print(f'demo.mp4: {sum(s for _, s in frames):.0f} s')
