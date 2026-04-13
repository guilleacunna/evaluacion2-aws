from django.shortcuts import render
from .models import Recluta

def home(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        planeta = request.POST.get('planeta')
        rango = request.POST.get('rango')
        Recluta.objects.create(nombre=nombre, planeta=planeta, rango=rango)
        return render(request, 'index.html', {'mensaje': f'¡La fuerza es intensa en ti, {nombre}!'})
    return render(request, 'index.html')