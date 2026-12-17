from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from urllib.request import urlopen
from .models import Depense, Notes, Tache

# Page d'accueil : rassemble les données et les affiche
def accueil(request, numero=0):
    notes = lire_notes()
    # API météo : picto | température | description
    meteo = urlopen("https://wttr.in/Brussels?m&lang=fr&format=%c|%t|%C").read().decode().split("|")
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
        "picto": meteo[0],
        "temperature": meteo[1],
        "temps": meteo[2],
        "depenses": depenses,
        "total": total,
    })

# Connexion : si c'est faux, on réaffiche la page avec un message
def connexion(request):
    user = authenticate(username=request.POST["username"], password=request.POST["password"])
    if user:
        login(request, user)
        return redirect("accueil")
    return render(request, "dashboard/accueil.html", {"erreur": "Identifiant ou mot de passe incorrect."})


# Mode clair / sombre : le choix est retenu dans la session
@login_required
def theme(request):
    request.session["clair"] = not request.session.get("clair")
    return redirect("accueil")


# Tâches

@login_required
def ajouter(request):
    Tache.objects.create(titre=request.POST["titre"])
    return redirect("accueil")


@login_required
def supprimer(request, pk):
    Tache.objects.filter(pk=pk).delete()
    return redirect("accueil")

# Fichier des notes (séparées par ---)

def lire_notes():
    fiche = Notes.objects.first()
    if fiche:
        return fiche.contenu.split("---")
    return [""]

def ecrire_notes(notes):
    Notes.objects.update_or_create(pk=1, defaults={"contenu": "---".join(notes)})


# Notes

@login_required
def nouvelle_note(request):
    notes = lire_notes()
    notes.append("")  # ajoute une note vide
    ecrire_notes(notes)
    return redirect("note", len(notes) - 1)  # ouvre la nouvelle note


@login_required
def modifier_note(request, numero):
    notes = lire_notes()
    notes[numero] = request.POST["texte"].replace("\r", "")  # \r : caractère en trop sous Windows
    ecrire_notes(notes)
    return redirect("note", numero)


@login_required
def supprimer_note(request, numero):
    notes = lire_notes()
    del notes[numero]
    ecrire_notes(notes)
    return redirect("accueil")


# Dépenses

@login_required
def ajouter_depense(request):
    if float(request.POST["montant"]) >= 0:
        Depense.objects.create(nom=request.POST["nom"], montant=request.POST["montant"])
    return redirect("accueil")


@login_required
def supprimer_depense(request, pk):
    Depense.objects.filter(pk=pk).delete()
    return redirect("accueil")