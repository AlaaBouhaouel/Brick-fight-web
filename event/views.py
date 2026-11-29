from django.conf import settings
from django.shortcuts import render

from . import content


def home(request):
    context = {
        "event": content.EVENT,
        "steps": content.STEPS,
        "specs": content.SPECS,
        "categories": content.CATEGORIES,
        "rules": content.RULES,
        "schedule": content.SCHEDULE,
        "prizes": content.PRIZES,
        "partners": content.PARTNERS,
        "faqs": content.FAQS,
        "registration_url": settings.REGISTRATION_URL,
        "event_date_iso": settings.EVENT_DATE_ISO,
        "training": content.TRAINING,
        "kit": content.KIT,
        "training_url": settings.TRAINING_URL,
        "kit_url": settings.KIT_URL,
    }
    return render(request, "event/index.html", context)
