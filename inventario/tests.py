import pytest
from django.db import IntegrityError
from django.db.models import ProtectedError
from django.urls import resolve
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from pytest_django.asserts import assertContains, assertNotContains

from .forms import MaterialForm
from .models import Material

pytestmark = pytest.mark.django_db


# --- Modelo -----------------------------------------------------------------


def test_material_str(pla_blanco):
    assert str(pla_blanco) == "PLA Blanco"


def test_cantidad_pedidos(pla_blanco, petg_gris, marta, irisas):
    assert pla_blanco.cantidad_pedidos() == 0
    assert petg_gris.cantidad_pedidos() == 2


def test_base_de_datos_no_acepta_material_repetido(pla_blanco):
    with pytest.raises(IntegrityError):
        Material.objects.create(nombre="PLA", color="Blanco", cantidad=5)


def test_material_con_pedidos_esta_protegido(petg_gris, marta):
    with pytest.raises(ProtectedError):
        petg_gris.delete()


# --- Formulario ---------------------------------------------------------------


def test_form_limpia_nombre_y_color():
    form = MaterialForm(data={"nombre": "pla", "color": "blanco", "cantidad": 10})
    assert form.is_valid()
    assert form.cleaned_data["nombre"] == "PLA"
    assert form.cleaned_data["color"] == "Blanco"


def test_form_acepta_color_con_espacio():
    form = MaterialForm(data={"nombre": "pla", "color": "azul claro", "cantidad": 10})
    assert form.is_valid()
    assert form.cleaned_data["color"] == "Azul claro"


def test_form_rechaza_color_con_numeros():
    form = MaterialForm(data={"nombre": "pla", "color": "Gris2", "cantidad": 10})
    assert not form.is_valid()
    assert form.errors["color"] == ["El color solo puede tener letras."]


# --- Páginas ------------------------------------------------------------------


def test_inicio(client):
    response = client.get("/inventario/")
    assertContains(response, "Inventario de Taller VHAJ")


def test_lista_de_materiales(client, petg_gris, marta):
    response = client.get("/inventario/materiales/")
    assertContains(response, "PETG Gris - 700 g - Pedidos: 1")


def test_lista_ordenada_por_nombre_y_color(client):
    Material.objects.create(nombre="PLA", color="Rojo")
    Material.objects.create(nombre="ABS", color="Negro")
    Material.objects.create(nombre="PLA", color="Blanco")
    html = client.get("/inventario/materiales/").content.decode()
    assert html.index("ABS Negro") < html.index("PLA Blanco") < html.index("PLA Rojo")


def test_lista_vacia(client):
    response = client.get("/inventario/materiales/")
    assertContains(response, "No hay materiales registrados.")


# --- Crear --------------------------------------------------------------------


def test_formulario_nuevo_abre(client):
    response = client.get("/inventario/materiales/nuevo/")
    assertContains(response, "Nuevo material")
    assertContains(response, "csrfmiddlewaretoken")


def test_crear_material(client):
    datos = {"nombre": "nylon", "color": "natural", "cantidad": 300}
    response = client.post("/inventario/materiales/nuevo/", datos)
    assert response.status_code == 302
    assert response.url == "/inventario/materiales/"
    assert Material.objects.filter(nombre="NYLON", color="Natural").exists()


def test_mensaje_al_crear(client):
    datos = {"nombre": "nylon", "color": "natural", "cantidad": 300}
    response = client.post("/inventario/materiales/nuevo/", datos, follow=True)
    assertContains(response, "Material NYLON Natural creado.")


def test_mensaje_se_muestra_una_sola_vez(client):
    datos = {"nombre": "nylon", "color": "natural", "cantidad": 300}
    client.post("/inventario/materiales/nuevo/", datos, follow=True)
    response = client.get("/inventario/materiales/")
    assertNotContains(response, "Material NYLON Natural creado.")


def test_no_crea_material_repetido(client, pla_blanco):
    datos = {"nombre": "pla", "color": "blanco", "cantidad": 5}
    response = client.post("/inventario/materiales/nuevo/", datos)
    assertContains(response, "Ya existe un material con ese nombre y color.")
    assert Material.objects.count() == 1


def test_no_crea_material_con_color_invalido(client):
    datos = {"nombre": "pla", "color": "Gris2", "cantidad": 5}
    response = client.post("/inventario/materiales/nuevo/", datos)
    assertContains(response, "El color solo puede tener letras.")
    assert Material.objects.count() == 0


# --- Editar -------------------------------------------------------------------


def test_editar_abre_con_los_datos(client, pla_blanco):
    response = client.get(f"/inventario/materiales/{pla_blanco.pk}/editar/")
    assertContains(response, "Editar material")
    assertContains(response, 'value="PLA"')
    assertContains(response, 'value="1000"')


def test_editar_material(client, pla_blanco):
    datos = {"nombre": "PLA", "color": "Blanco", "cantidad": 800}
    response = client.post(f"/inventario/materiales/{pla_blanco.pk}/editar/", datos)
    assert response.status_code == 302
    assert response.url == "/inventario/materiales/"
    pla_blanco.refresh_from_db()
    assert pla_blanco.cantidad == 800
    assert Material.objects.count() == 1


def test_mensaje_al_editar(client, pla_blanco):
    datos = {"nombre": "PLA", "color": "Blanco", "cantidad": 800}
    response = client.post(
        f"/inventario/materiales/{pla_blanco.pk}/editar/", datos, follow=True
    )
    assertContains(response, "Material PLA Blanco actualizado.")


def test_editar_material_que_no_existe(client):
    response = client.get("/inventario/materiales/99/editar/")
    assert response.status_code == 404


# --- Borrar -------------------------------------------------------------------


def test_confirmacion_de_borrado(client, pla_blanco):
    response = client.get(f"/inventario/materiales/{pla_blanco.pk}/borrar/")
    assertContains(response, "¿Seguro que quieres borrar PLA Blanco?")


def test_get_no_borra(client, pla_blanco):
    client.get(f"/inventario/materiales/{pla_blanco.pk}/borrar/")
    assert Material.objects.filter(pk=pla_blanco.pk).exists()


def test_post_borra(client, pla_blanco):
    response = client.post(f"/inventario/materiales/{pla_blanco.pk}/borrar/")
    assert response.status_code == 302
    assert response.url == "/inventario/materiales/"
    assert not Material.objects.filter(pk=pla_blanco.pk).exists()


def test_mensaje_al_borrar(client, pla_blanco):
    response = client.post(
        f"/inventario/materiales/{pla_blanco.pk}/borrar/", follow=True
    )
    assertContains(response, "Material PLA Blanco borrado.")


def test_material_en_uso_avisa_y_no_se_borra(client, petg_gris, marta):
    url = f"/inventario/materiales/{petg_gris.pk}/borrar/"
    assertContains(
        client.get(url), "No se puede borrar PETG Gris. Pedidos que lo usan: 1."
    )
    response = client.post(url)
    assert response.status_code == 200
    assert Material.objects.filter(pk=petg_gris.pk).exists()


# --- Admin --------------------------------------------------------------------


def test_admin_busca_materiales(admin_client, pla_blanco, petg_gris):
    response = admin_client.get("/admin/inventario/material/?q=PLA")
    assertContains(response, "Blanco")
    assertNotContains(response, "Gris")


# --- Clase 6: la lista es una ListView ------------------------------------------


def test_lista_tiene_su_titulo(client):
    assertContains(client.get("/inventario/materiales/"), "Materiales del taller")


def test_lista_es_una_listview():
    vista = getattr(resolve("/inventario/materiales/").func, "view_class", None)
    mensaje = "La lista de materiales todavía es una vista de función"
    assert vista is not None and issubclass(vista, ListView), mensaje


# --- Clase 7: crear y editar son vistas de clase ----------------------------------


def test_crear_es_una_createview():
    vista = getattr(resolve("/inventario/materiales/nuevo/").func, "view_class", None)
    mensaje = "Crear material todavía es una vista de función"
    assert vista is not None and issubclass(vista, CreateView), mensaje


def test_editar_es_una_updateview():
    vista = getattr(
        resolve("/inventario/materiales/1/editar/").func, "view_class", None
    )
    mensaje = "Editar material todavía es una vista de función"
    assert vista is not None and issubclass(vista, UpdateView), mensaje


# --- Clase 8: borrar es una vista de clase ----------------------------------------


def test_borrar_es_una_deleteview():
    vista = getattr(
        resolve("/inventario/materiales/1/borrar/").func, "view_class", None
    )
    mensaje = "Borrar material todavía es una vista de función"
    assert vista is not None and issubclass(vista, DeleteView), mensaje
