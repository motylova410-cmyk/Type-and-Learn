from django.urls import path

from . import views


urlpatterns = [
    path("", views.input_view, name="input"),
    path("start/", views.start_view, name="start"),
    path("practice/", views.practice_view, name="practice"),
    path("reset/", views.reset_view, name="reset"),
    path("complete/", views.complete_view, name="complete"),
    path("done/", views.done_view, name="done"),
]
