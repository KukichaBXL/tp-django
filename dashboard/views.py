from django.shortcuts import render

from .models import Tache


def accueil(request):
    contexte = {
        "taches": Tache.objects.filter(faite=False),
    }
    return render(request, "dashboard/accueil.html", contexte)