from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Proyecto
from .forms import ProyectoForm


def lista_proyectos(request):
    """
    Lista todos los proyectos con paginación (10 por página),
    ordenados por fecha_actualizacion descendente.
    """
    proyectos_list = Proyecto.objects.all().order_by('-fecha_actualizacion')
    paginator = Paginator(proyectos_list, 10)

    page = request.GET.get('page', 1)

    try:
        proyectos = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        proyectos = paginator.page(1)

    return render(request, 'proyectos/project_list.html', {'proyectos': proyectos})


def create_project(request):
    form = ProyectoForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('proyectos:lista')

    return render(request, 'proyectos/project_form.html', {'form': form})


def edit_project(request, pk):
    proyecto = get_object_or_404(Proyecto, pk=pk)
    form = ProyectoForm(request.POST or None, instance=proyecto)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('proyectos:lista')

    return render(request, 'proyectos/project_form.html', {'form': form})


def delete_project(request, pk):
    proyecto = get_object_or_404(Proyecto, pk=pk)

    if request.method == 'POST':
        proyecto.delete()
        return redirect('proyectos:lista')

    return render(request, 'proyectos/project_confirm_delete.html', {'proyecto': proyecto})

def inicio(request):
    """
    Página principal de Gestión Pro.
    """
    context = {
        'sistema': 'Gestión Pro',
        'descripcion': 'Sistema de gestión de proyectos empresariales'
    }
    return render(request, 'inicio.html', context)