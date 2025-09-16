from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Bienvenido a Chango 🚀</h1><p>Tu API está funcionando correctamente.</p>")

urlpatterns = [
    path('', home),  # Página raíz personalizada
    path('admin/', admin.site.urls),
    path('app/', include('app.urls')),
]
