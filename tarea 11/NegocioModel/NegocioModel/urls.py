"""
URL configuration for NegocioModel project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from tiendaApi import views as vistasApi

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', vistas.inicio, name='inicio'),
    path('empleadoAdd/', vistas.crear_empleado, name='crearEmpleados'),
    path('empleadoEdit/<int:empleado_id>/', vistas.cargar_editar_empleado, name='editarEmpleado'),
    path('empleadoEditado/<int:empleado_id>/', vistas.editar_empleado, name='empleadoEditado'),
    path('empleadoDel/<int:empleado_id>/', vistas.eliminar_empleado, name='eliminarEmpleado'),
    path('accounts/', include('django.contrib.auth.urls')),
    # Ruta de la Api Restful
    path('empleadosApi/', vistasApi.empleadosApi, name='empleadosApi'),
]