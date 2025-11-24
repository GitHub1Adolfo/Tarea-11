from django.shortcuts import render
from tiendaApp.models import Empleado
from django.http import JsonResponse

# Create your views here.
def empleadosApi(request):
    empleados = Empleado.objects.all()
    data = {
        'empleados': list(
            empleados.values('run', 'nombre', 'paterno', 'sueldo', 'cargo')
        )
    }
    return JsonResponse(data)