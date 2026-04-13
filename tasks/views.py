from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required # Décorateur pour protéger les vues
from django.contrib.auth.forms import UserCreationForm # Formulaire d'inscription intégré à Django
from django.contrib.auth import login # Fonction pour connecter un utilisateur après l'inscription
from .models import Task

@login_required # Oblige l'utilisateur à être connecté pour accéder à cette vue si ce n'est pas le cas, il sera redirigé vers la page de login
def list_tasks(request):
    if request.method == 'POST':
        titre = request.POST.get('titre') # Récupère le titre de la tâche
        description = request.POST.get('description') # Récupère la description de la tâche
        Task.objects.create(titre=titre, description=description, utilisateur=request.user) # Crée la tâche et l'associe à l'utilisateur connecté
        return redirect('list_tasks') # Redirige vers la page d'accueil après la création
    tasks = Task.objects.filter(utilisateur=request.user) # Récupère uniquement les tâches de l'utilisateur connecté
    return render(request, 'tasks/list.html', {'tasks': tasks}) # Affiche la liste des tâches

@login_required # Oblige l'utilisateur à être connecté pour accéder à cette vue si ce n'est pas le cas, il sera redirigé vers la page de login
def supprimer_task(request, id):
    task = get_object_or_404(Task, id=id, utilisateur=request.user) # Récupère la tâche ou retourne une erreur 404
    task.delete() # Supprime la tâche de la base de données
    return redirect('list_tasks') # Redirige vers la page d'accueil après la suppression

@login_required # Oblige l'utilisateur à être connecté pour accéder à cette vue si ce n'est pas le cas, il sera redirigé vers la page de login
def toogle_task(request, id):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=id, utilisateur=request.user) # Récupère la tâche ou retourne une erreur 404
        task.terminee = not task.terminee # Bascule l'état de la tâche (terminée ou non)
        task.save() # Enregistre les modifications dans la base de données
    return redirect('list_tasks') # Redirige vers la page d'accueil après la bascule

@login_required # Oblige l'utilisateur à être connecté pour accéder à cette vue si ce n'est pas le cas, il sera redirigé vers la page de login
def modifier_task(request, id):
    task = get_object_or_404(Task, id=id, utilisateur=request.user) # Récupère la tâche ou retourne une erreur 404
    if request.method == 'POST':
        task.titre = request.POST.get('titre') # Récupère le nouveau titre de la tâche
        task.description = request.POST.get('description') # Récupère la nouvelle description de la tâche
        task.save() # Enregistre les modifications dans la base de données
        return redirect('list_tasks') # Redirige vers la page d'accueil après la modification
    return render(request, 'tasks/edit.html', {'task': task}) # Affiche le formulaire de modification

def register(request):
    form = UserCreationForm(request.POST or None) # Crée une instance du formulaire d'inscription avec les données POST si disponibles
    if request.method == 'POST' and form.is_valid(): # Vérifie si la requête est POST et si le formulaire est valide
        user = form.save() # Enregistre le nouvel utilisateur dans la base de données
        login(request, user) # Connecte automatiquement l'utilisateur après l'inscription
        return redirect('list_tasks') # Redirige vers la page d'accueil après l'inscription réussie
    return render(request, 'tasks/register.html', {'form': form}) # Affiche le formulaire d'inscription