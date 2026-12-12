from django.urls import include, path

from . import views

urlpatterns = [
    path("", views.accueil, name="accueil"),
]