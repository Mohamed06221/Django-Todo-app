from django.contrib import admin
from .models import Task





class TaskAdmin(admin.ModelAdmin):
    list_display = ('titre', 'description', 'terminee', 'date_creation') # Affiche ces champs dans la liste des tâches dans l'interface d'administration

admin.site.register(Task, TaskAdmin)
