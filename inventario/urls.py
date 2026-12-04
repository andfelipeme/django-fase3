from django.urls import path

from . import views

app_name = "inventario"
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("materiales/", views.MaterialListView.as_view(), name="materiales"),
    path(
        "materiales/nuevo/", views.MaterialCreateView.as_view(), name="nuevo_material"
    ),
    path(
        "materiales/<int:pk>/editar/",
        views.MaterialUpdateView.as_view(),
        name="editar_material",
    ),
    path(
        "materiales/<int:pk>/borrar/",
        views.MaterialDeleteView.as_view(),
        name="borrar_material",
    ),
]
