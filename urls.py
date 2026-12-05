from django.urls import path

from . import views

urlpatterns = [
    path("", views.slot_timetable, name="slot_timetable"),
]
