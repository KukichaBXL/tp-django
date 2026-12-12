from django.shortcuts import redirect, render
from urllib.request import urlopen
from .models import Depense, Tache

from django.contrib.admin.views.decorators import staff_member_required

# @staff_member_required
def accueil(request, numero=0):
    notes = lire_notes()
    depenses = Depense.objects.all()
    total = 0
    for depense in depenses:
        total = total + depense.montant

    return render(request, "dashboard/accueil.html", {
        "taches": Tache.objects.all(),
        "notes": notes,
        "numero": numero,
        "texte": notes[numero],
        "meteo": urlopen("https://wttr.in/Brussels?m&format=3").read().decode(),
        "depenses": depenses,
        "total": total,
    })



def lire_notes():
    with open("notes.txt") as fichier:
        return fichier.read().split("---")


def ecrire_notes(notes):
    with open("notes.txt", "w") as fichier:
        fichier.write("---".join(notes))


def ajouter(request):
    Tache.objects.create(titre=request.POST["titre"])
    return redirect("accueil")


def supprimer(request, pk):
    Tache.objects.filter(pk=pk).delete()
    return redirect("accueil")


def nouvelle_note(request):
    notes = lire_notes()
    notes.append("")
    ecrire_notes(notes)
    return redirect("note", len(notes) - 1)


def modifier_note(request, numero):
    notes = lire_notes()
    notes[numero] = request.POST["texte"].replace("\r", "")
    ecrire_notes(notes)
    return redirect("note", numero)


def supprimer_note(request, numero):
    notes = lire_notes()
    del notes[numero]
    ecrire_notes(notes)
    return redirect("accueil")

def ajouter_depense(request):
    Depense.objects.create(nom=request.POST["nom"], montant=request.POST["montant"])
    return redirect("accueil")