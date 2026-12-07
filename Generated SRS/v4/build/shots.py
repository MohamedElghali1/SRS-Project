"""Retakes the app screenshots of section 4.1 into Generated App/screenshots/ (needs Django and Edge).

    python "Generated SRS\\v4\\build\\shots.py"
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
APP = Path(__file__).resolve().parents[3] / 'Generated App'
OUT = APP / 'screenshots'
sys.path[:0] = [str(APP), str(Path(__file__).resolve().parents[2] / 'build')]
from build import EDGE_PATHS  # noqa: E402

os.environ['DJANGO_SETTINGS_MODULE'] = 'hmsp.settings'
import django  # noqa: E402
from django.conf import settings  # noqa: E402

TMP = Path(tempfile.mkdtemp())
settings.DATABASES['default']['NAME'] = TMP / 'shots.sqlite3'  # never the local demo database
django.setup()

from django.core.management import call_command  # noqa: E402
from django.test import Client  # noqa: E402

from market.models import Booking, ServiceRequest  # noqa: E402
from market.seed import seed  # noqa: E402

CSS = (APP / 'static' / 'style.css').read_text(encoding='utf-8')
EDGE = next(p for p in EDGE_PATHS if os.path.exists(p))


def shot(name, url, height, user=None):
    client = Client()
    if user:
        assert client.login(username=user, password='admin' if user == 'admin' else 'demo')
    reply = client.get(url)
    assert reply.status_code == 200, (url, reply.status_code)
    page = TMP / f'{name}.html'
    page.write_text(reply.content.decode().replace('<link rel="stylesheet" href="/static/style.css">',
                                                   f'<style>{CSS}</style>'),
                    encoding='utf-8')
    out = OUT / f'{name}.png'
    out.unlink(missing_ok=True)
    subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={TMP / "profile"}',
                    '--virtual-time-budget=5000',
                    f'--window-size=1100,{height}', '--force-device-scale-factor=2', f'--screenshot={out}',
                    page.as_uri()], capture_output=True, timeout=120)
    for _ in range(60):  # Edge can hand over to a second process and write the picture after it returns
        if out.exists() and out.stat().st_size:
            break
        time.sleep(0.5)
    assert out.exists(), name
    print(name)


call_command('migrate', verbosity=0)
seed()
OUT.mkdir(exist_ok=True)
sink = ServiceRequest.objects.get(description__startswith='Water is leaking')
shot('home', '/', 800)
shot('login', '/login/', 560)
shot('new_request', '/request/new/?category=1', 760, 'sara')
shot('quotations', f'/request/{sink.pk}/', 640, 'sara')
shot('technician', '/dashboard/', 560, 'omar')
done = Booking.objects.create(quotation=sink.quotations.get(technician__username='omar'), status=Booking.COMPLETED)
shot('booking', f'/booking/{done.pk}/', 860, 'sara')
done.complaints.create(text='The cabinet door was left loose.')
shot('admin', '/manage/', 2020, 'admin')
shutil.rmtree(TMP, ignore_errors=True)
