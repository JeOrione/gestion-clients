import os
from django.core.wsgi import get_wsgi_application
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()

call_command('migrate', interactive=False)

from django.contrib.auth import get_user_model

User = get_user_model()
admin_email = os.environ.get('ADMIN_EMAIL')
admin_pass = os.environ.get('ADMIN_PASSWORD')

if admin_email and admin_pass:
    user, created = User.objects.get_or_create(
        username=admin_email,
        defaults={'email': admin_email},
    )
    user.email = admin_email
    user.is_staff = True
    user.is_superuser = True
    user.set_password(admin_pass)
    user.save()

app = application
