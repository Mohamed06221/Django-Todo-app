from django.urls import path
from .views import list_tasks
from .views import supprimer_task
from .views import toogle_task
from .views import modifier_task
from .views import register


urlpatterns = [
    path('', list_tasks, name='list_tasks'), # L'URL de la page d'accueil affiche la liste des tâches
    path('delete/<int:id>/', supprimer_task, name='delete_task'), # L'URL pour supprimer une tâche en fonction de son ID
    path('toggle/<int:id>/', toogle_task, name='toggle_task'), # L'URL pour basculer l'état d'une tâche en fonction de son ID
    path('edit/<int:id>/', modifier_task, name='edit_task'), # L'URL pour modifier une tâche en fonction de son ID
    path('register/', register, name='register'), # L'URL pour la page d'inscription des utilisateurs
]