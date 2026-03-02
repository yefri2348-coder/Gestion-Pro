from django.contrib import admin
from django.urls import path, include
from proyectos.views import inicio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),
    path('proyectos/', include('proyectos.urls')),
]