from django.urls import path
from . import views

app_name = 'proyectos'

urlpatterns = [
    path('', views.lista_proyectos, name='lista'),
    path('crear/', views.create_project, name='crear'),
    path('editar/<int:pk>/', views.edit_project, name='editar'),
    path('eliminar/<int:pk>/', views.delete_project, name='eliminar'),
]