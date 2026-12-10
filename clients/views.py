
from django.shortcuts import render, redirect, get_object_or_404
from .models import Client
from .forms import ClientForm
from django.contrib.auth.decorators import user_passes_test

def est_admin(user):
    return user.is_authenticated and user.is_superuser

def liste_clients(request):
    recherche = request.GET.get('q', '')

    clients = Client.objects.all().order_by('-date_creation')

    if recherche:
        clients = clients.filter(
            nom__icontains=recherche
        ) | clients.filter(
            prenom__icontains=recherche
        )

    return render(request, 'clients/liste.html', {
        'clients': clients,
        'recherche': recherche
    })


def ajouter_client(request):
    if request.method == 'POST':
        formulaire = ClientForm(request.POST)

        if formulaire.is_valid():
            formulaire.save()
            return redirect('liste_clients')
    else:
        formulaire = ClientForm()

    return render(request, 'clients/formulaire.html', {
        'formulaire': formulaire,
        'titre': 'Ajouter un client'
    })


def modifier_client(request, id):
    client = get_object_or_404(Client, id=id)

    if request.method == 'POST':
        formulaire = ClientForm(request.POST, instance=client)

        if formulaire.is_valid():
            formulaire.save()
            return redirect('liste_clients')
    else:
        formulaire = ClientForm(instance=client)

    return render(request, 'clients/formulaire.html', {
        'formulaire': formulaire,
        'titre': 'Modifier un client'
    })


def supprimer_client(request, id):
    client = get_object_or_404(Client, id=id)

    if request.method == 'POST':
        client.delete()
        return redirect('liste_clients')

    return render(request, 'clients/supprimer.html', {
        'client': client
    })
@user_passes_test(est_admin, login_url='/accounts/login/')
def supprimer_client(request, id):
    ...  # votre code existant, inchangé
