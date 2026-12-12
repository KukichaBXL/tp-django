from django.urls import path

from . import views

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("ajouter/", views.ajouter, name="ajouter"),
    path("terminer/<int:pk>/", views.terminer, name="terminer"),
]