import os
from django.core.wsgi import get_wsgi_application
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()

call_command('migrate', interactive=False)

# Création automatique de l'admin
from django.contrib.auth import get_user_model

User = get_user_model()
admin_email = os.environ.get('ADMIN_EMAIL')
admin_pass = os.environ.get('ADMIN_PASSWORD')

if admin_email and admin_pass:
    if not User.objects.filter(username=admin_email).exists():
        User.objects.create_superuser(
            username=admin_email,
            email=admin_email,
            password=admin_pass,
        )

app = application
