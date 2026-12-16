from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.http import HttpResponse
from django.shortcuts import render
from django.template import TemplateDoesNotExist
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework import viewsets
from .forms import PeliculaForm, SerieForm
from .models import Pelicula, Serie
from .serializers import PeliculaSerializer, SerieSerializer


# --- VISTAS GENERALES ---

def bienvenida(request):
    return render(request, 'catalogo/bienvenida.html')


def mi_error_404(request, exception):
    try:
        return render(request, 'catalogo/404.html', status=404)
    except TemplateDoesNotExist:
        return HttpResponse("<h1>404 - Página no encontrada</h1>", status=404)


# --- VISTAS DE LA API REST (CRUD COMPLETO) ---

class PeliculaViewSet(viewsets.ModelViewSet):
    """CRUD completo para gestionar películas del catálogo."""
    queryset = Pelicula.objects.all()
    serializer_class = PeliculaSerializer


class SerieViewSet(viewsets.ModelViewSet):
    """CRUD completo para gestionar series del catálogo."""
    queryset = Serie.objects.all()
    serializer_class = SerieSerializer


# --- VISTAS CRUD WEB (CBV CON AUTENTICACIÓN Y PERMISOS) ---

class PeliculaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Pelicula
    template_name = 'catalogo/pelicula_list.html'
    context_object_name = 'peliculas'
    permission_required = 'catalogo.view_pelicula'
    raise_exception = True


class PeliculaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Pelicula
    template_name = 'catalogo/pelicula_detail.html'
    context_object_name = 'pelicula'
    permission_required = 'catalogo.view_pelicula'
    raise_exception = True


class PeliculaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Pelicula
    form_class = PeliculaForm
    template_name = 'catalogo/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')
    permission_required = 'catalogo.add_pelicula'
    raise_exception = True


class PeliculaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Pelicula
    form_class = PeliculaForm
    template_name = 'catalogo/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')
    permission_required = 'catalogo.change_pelicula'
    raise_exception = True


class PeliculaDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Pelicula
    template_name = 'catalogo/pelicula_confirm_delete.html'
    context_object_name = 'pelicula'
    success_url = reverse_lazy('pelicula_list')
    permission_required = 'catalogo.delete_pelicula'
    raise_exception = True


class SerieListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Serie
    template_name = 'catalogo/serie_list.html'
    context_object_name = 'series'
    permission_required = 'catalogo.view_serie'
    raise_exception = True


class SerieDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Serie
    template_name = 'catalogo/serie_detail.html'
    context_object_name = 'serie'
    permission_required = 'catalogo.view_serie'
    raise_exception = True


class SerieCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Serie
    form_class = SerieForm
    template_name = 'catalogo/serie_form.html'
    success_url = reverse_lazy('serie_list')
    permission_required = 'catalogo.add_serie'
    raise_exception = True


class SerieUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Serie
    form_class = SerieForm
    template_name = 'catalogo/serie_form.html'
    success_url = reverse_lazy('serie_list')
    permission_required = 'catalogo.change_serie'
    raise_exception = True


class SerieDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Serie
    template_name = 'catalogo/serie_confirm_delete.html'
    context_object_name = 'serie'
    success_url = reverse_lazy('serie_list')
    permission_required = 'catalogo.delete_serie'
    raise_exception = True