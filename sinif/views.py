from django.shortcuts import render
from .models import Soha,Sinif,Shahar,Markaz


# Create your views here.

def home(reqeust):
    markaz = Markaz.objects.all().order_by('-id')
    context = {'markaz':markaz}
    return  render(reqeust,'home.html',context)

def prof(request):
    soha = Soha.objects.all()
    context = {'soha': soha}
    return render(request, 'soha.html', context)

