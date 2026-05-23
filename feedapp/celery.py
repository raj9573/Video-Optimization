import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "feedapp.settings")

app = Celery("feedapp")

# Load config from Django settings
app.config_from_object("django.conf:settings", namespace="CELERY")

# Auto-discover tasks
app.autodiscover_tasks()