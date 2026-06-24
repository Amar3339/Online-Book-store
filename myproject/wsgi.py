"""
WSGI config for myproject project - Vercel compatible.
"""

import os
import django
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

# Initialize Django
django.setup()

# Run migrations automatically on cold start (Vercel serverless)
from django.core.management import call_command
try:
    call_command('migrate', '--run-syncdb', verbosity=0)
except Exception as e:
    print(f"Migration warning: {e}")

application = get_wsgi_application()
