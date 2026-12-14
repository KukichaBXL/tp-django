from django.urls import path

from . import views

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("connexion/", views.connexion, name="connexion"),
    path("theme/", views.theme, name="theme"),
    path("ajouter/", views.ajouter, name="ajouter"),
    path("supprimer/<int:pk>/", views.supprimer, name="supprimer"),
    path("note/<int:numero>/", views.accueil, name="note"),
    path("note/nouvelle/", views.nouvelle_note, name="nouvelle_note"),
    path("note/<int:numero>/modifier/", views.modifier_note, name="modifier_note"),
    path("note/<int:numero>/supprimer/", views.supprimer_note, name="supprimer_note"),
    path("depense/ajouter/", views.ajouter_depense, name="ajouter_depense"),
    path("depense/<int:pk>/supprimer/", views.supprimer_depense, name="supprimer_depense"),
]