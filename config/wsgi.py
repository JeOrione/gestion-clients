import os
from django.core.wsgi import get_wsgi_application
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()

# Crée les tables dans /tmp/db.sqlite3 au démarrage
call_command('migrate', interactive=False)

app = application
