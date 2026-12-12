from django.shortcuts import redirect, render

from .models import Tache


def accueil(request):
    taches = Tache.objects.filter(faite=False)
    return render(request, "dashboard/accueil.html", {"taches": taches})


def ajouter(request):
    Tache.objects.create(titre=request.POST["titre"])
    return redirect("accueil")


def terminer(request, pk):
    Tache.objects.filter(pk=pk).update(faite=True)
    return redirect("accueil")