from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PeliculaViewSet,
    SerieViewSet,
    bienvenida,
    PeliculaListView,
    PeliculaDetailView,
    PeliculaCreateView,
    PeliculaUpdateView,
    PeliculaDeleteView,
    SerieListView,
    SerieDetailView,
    SerieCreateView,
    SerieUpdateView,
    SerieDeleteView,
)

# Configuración del Router para los endpoints REST
router = DefaultRouter()
router.register(r'peliculas', PeliculaViewSet)
router.register(r'series', SerieViewSet)

urlpatterns = [
    path('', bienvenida, name='bienvenida'),
    path('api/', include(router.urls)),

    path('peliculas/', PeliculaListView.as_view(), name='pelicula_list'),
    path('peliculas/nueva/', PeliculaCreateView.as_view(), name='pelicula_create'),
    path('peliculas/<int:pk>/', PeliculaDetailView.as_view(), name='pelicula_detail'),
    path('peliculas/<int:pk>/editar/', PeliculaUpdateView.as_view(), name='pelicula_update'),
    path('peliculas/<int:pk>/eliminar/', PeliculaDeleteView.as_view(), name='pelicula_delete'),

    path('series/', SerieListView.as_view(), name='serie_list'),
    path('series/nueva/', SerieCreateView.as_view(), name='serie_create'),
    path('series/<int:pk>/', SerieDetailView.as_view(), name='serie_detail'),
    path('series/<int:pk>/editar/', SerieUpdateView.as_view(), name='serie_update'),
    path('series/<int:pk>/eliminar/', SerieDeleteView.as_view(), name='serie_delete'),
]