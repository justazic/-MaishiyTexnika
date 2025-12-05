from django.shortcuts import render
from django.http import HttpResponse
from .models import Mahsulot, Kategoriya

# Create your views here.

def hamma_texnikalar(request):
    mahsulotlar = Mahsulot.objects.all().order_by('-id') 
    kategoriyalar = Kategoriya.objects.all() .order_by('id')
    context = {'mahsulotlar': mahsulotlar, 'kategoriyalar': kategoriyalar}
    return render(request, 'main.html', context)

def filter_mahsulotlar(request, kat_id):
    mahsulotlar = Mahsulot.objects.filter(kategoriya__id = kat_id).order_by('-id')
    kategpriyalar = Kategoriya.objects.all().order_by('id')
    context = {'mahsulotlar': mahsulotlar, 'kategoriyalar': kategpriyalar}
    
    return render(request, 'main.html', context)

def mahsulot_detail(request, pk):
    mahsulot = Mahsulot.objects.filter(id=pk).first()
    context = {'mahsulot': mahsulot}
    
    return render(request, 'detail.html', context)
