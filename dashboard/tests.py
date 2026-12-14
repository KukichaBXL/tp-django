from django.contrib.auth.models import User
from django.test import TestCase

from .models import Tache


class DashboardTests(TestCase):
    def test_mauvais_mot_de_passe(self):
        reponse = self.client.post("/connexion/", {"username": "robin", "password": "faux"})
        self.assertContains(reponse, "incorrect")

    def test_ajout_refuse_sans_connexion(self):
        self.client.post("/ajouter/", {"titre": "Test"})
        self.assertEqual(Tache.objects.count(), 0)

    def test_ajout_avec_connexion(self):
        User.objects.create_user("robin", password="secret-123")
        self.client.login(username="robin", password="secret-123")
        self.client.post("/ajouter/", {"titre": "Test"})
        self.assertEqual(Tache.objects.count(), 1)