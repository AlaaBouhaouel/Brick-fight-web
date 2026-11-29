from django.urls import include, path

urlpatterns = [
    path("", include("event.urls")),
]
