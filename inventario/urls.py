from django.urls import path

from . import views

app_name = "inventario"
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("materiales/", views.MaterialListView.as_view(), name="materiales"),
    path("materiales/nuevo/", views.nuevo_material, name="nuevo_material"),
    path("materiales/<int:pk>/editar/", views.editar_material, name="editar_material"),
    path("materiales/<int:pk>/borrar/", views.borrar_material, name="borrar_material"),
]
