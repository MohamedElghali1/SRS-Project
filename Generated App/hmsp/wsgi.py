import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hmsp.settings')
application = get_wsgi_application()

# a fresh server (every Vercel cold start) builds its own database with the demo data
from django.core.management import call_command  # noqa: E402

from market.seed import seed  # noqa: E402

call_command('migrate', verbosity=0)
seed()
