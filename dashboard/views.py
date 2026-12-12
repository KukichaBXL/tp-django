from django.shortcuts import redirect, render
from urllib.request import urlopen
from .models import Depense, Tache


# Page d'accueil : rassemble les données et les affiche
def accueil(request, numero=0):
    notes = lire_notes()
    depenses = Depense.objects.all()
    # Total des dépenses
    total = 0
    for depense in depenses:
        total = total + depense.montant

    return render(request, "dashboard/accueil.html", {
        "taches": Tache.objects.all(),
        "notes": notes,
        "numero": numero,  # numéro de la note ouverte
        "texte": notes[numero],  # contenu de cette note
        "meteo": urlopen("https://wttr.in/Brussels?m&format=3").read().decode(),  # API météo
        "depenses": depenses,
        "total": total,
    })

# Tâches

def ajouter(request):
    Tache.objects.create(titre=request.POST["titre"])
    return redirect("accueil")


def supprimer(request, pk):
    Tache.objects.filter(pk=pk).delete()
    return redirect("accueil")

# Fichier des notes (séparées par ---)

def lire_notes():
    with open("notes.txt") as fichier:
        return fichier.read().split("---")


def ecrire_notes(notes):
    with open("notes.txt", "w") as fichier:
        fichier.write("---".join(notes))


# Notes

def nouvelle_note(request):
    notes = lire_notes()
    notes.append("")  # ajoute une note vide
    ecrire_notes(notes)
    return redirect("note", len(notes) - 1)  # ouvre la nouvelle note


def modifier_note(request, numero):
    notes = lire_notes()
    notes[numero] = request.POST["texte"].replace("\r", "")  # \r : caractère en trop sous Windows
    ecrire_notes(notes)
    return redirect("note", numero)


def supprimer_note(request, numero):
    notes = lire_notes()
    del notes[numero]
    ecrire_notes(notes)
    return redirect("accueil")


# Dépenses

def ajouter_depense(request):
    Depense.objects.create(nom=request.POST["nom"], montant=request.POST["montant"])
    return redirect("accueil")


def supprimer_depense(request, pk):
    Depense.objects.filter(pk=pk).delete()
    return redirect("accueil")