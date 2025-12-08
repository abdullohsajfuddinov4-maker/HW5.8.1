from django.shortcuts import render,redirect
from .models import Markaz, Soha, Sinif
from django.contrib import messages


def home(request):
    markazs = Markaz.objects.all()
    return render(request, 'home.html', {'markazs': markazs})


def prof(request, pk):
    markaz = Markaz.objects.filter(pk=pk).first()
    sohas = Soha.objects.filter(
        pk__in=Sinif.objects.filter(markaz=markaz).values_list('soha', flat=True)
    ).distinct()
    return render(request, 'prof.html', {'markaz': markaz, 'sohas': sohas})


def clas(request, pk):
    soha = Soha.objects.filter(pk=pk).first()
    sinifs = Sinif.objects.filter(soha=soha)
    return render(request, 'clas.html', {'soha': soha, 'sinifs': sinifs})


def full(request, pk):
    sinif = Sinif.objects.filter(pk=pk).first()
    return render(request, 'full.html', {'sinif': sinif})

def create_sinf(request):
    if request.method == 'POST':
        markaz_id = request.POST.get('markaz')
        soha_id = request.POST.get('soha')

        markaz = Markaz.objects.filter(pk=markaz_id).first()
        soha = Soha.objects.filter(pk=soha_id).first()

        sinif = Sinif.objects.create(
            markaz=markaz,
            name=request.POST.get('name'),
            soha=soha,
            ustoz=request.POST.get('ustoz'),
            vaqt=request.POST.get('vaqt'),
            price=request.POST.get('price'),
            create_at=request.POST.get('create_at'),
        )

        messages.info(request, 'Sinif qo‘shildi')
        return redirect('full', sinif.pk)

    markazs = Markaz.objects.all()
    sohas = Soha.objects.all()
    return render(request, 'create.html', {'markazs': markazs, 'sohas': sohas})