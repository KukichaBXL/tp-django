from django.db import models


class Tache(models.Model):
    titre = models.CharField(max_length=100)
    faite = models.BooleanField(default=False)

    def __str__(self):
        return self.titre