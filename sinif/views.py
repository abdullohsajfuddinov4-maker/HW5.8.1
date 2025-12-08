from django.shortcuts import render
from .models import Markaz, Soha, Sinif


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
