from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    terminee = models.BooleanField(default=False)
    date_creation = models.DateTimeField(auto_now_add=True) # auto_now_add=True permet de définir automatiquement la date de création lors de l'enregistrement de la tâche

    def __str__(self):
        return self.titre