from django.shortcuts import render,redirect,get_object_or_404
from .forms import FormEmployeur
from.models import Employeur
from django.contrib import messages


def afficher(request):
    obj = Employeur.objects.all()
    return render(request,'creation/afficher.html',{'obj':obj})


def accueill(request):
    form = FormEmployeur(request.POST)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request,'Employer bien enregistrer')
            return redirect('afficher')
        else:
            form = FormEmployeur()
            messages.error(request,'ressayer svp')        
    return render(request,'creation/accueill.html',{'form':form})


def modifier(request,pk):
    mod = get_object_or_404(Employeur,pk=pk)
    if request.method == 'POST':
        form = FormEmployeur(request.POST,instance=mod)
        if form.is_valid():
            form.save()
            messages.success(request,'Employeur bien modifier')
            return redirect('afficher')
    else:
        messages.error(request,'veuillez ressayer svp')
        form = FormEmployeur(instance=mod)
    return render(request,'creation/modifier.html',{'form':form,'mod':mod})


def confirmer(request,pk):
    supr = get_object_or_404(Employeur,pk=pk)
    if request.method=='POST':
        if "delete" in request.POST:
            supr.delete()
            messages.success(request,'Employeur bien suprimer')
            return redirect ('afficher')
    return render(request,'creation/confirmer.html',{'supr':supr})
    