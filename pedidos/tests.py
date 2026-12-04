from datetime import timedelta

import pytest
from django.urls import resolve
from django.utils import timezone
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from pytest_django.asserts import assertContains, assertNotContains

from .forms import PedidoForm
from .models import Pedido

pytestmark = pytest.mark.django_db


# --- Modelo -----------------------------------------------------------------


def test_pedido_str(marta):
    assert str(marta) == "Marta - 0005.stl"


def test_fecha_se_llena_sola(marta):
    assert marta.fecha is not None


# --- Formulario ---------------------------------------------------------------


def test_form_limpia_cliente_y_pieza(petg_gris):
    datos = {
        "cliente": "laura gomez",
        "pieza": "Soporte.STL",
        "material": petg_gris.pk,
        "cantidad": 4,
    }
    form = PedidoForm(data=datos)
    assert form.is_valid()
    assert form.cleaned_data["cliente"] == "Laura Gomez"
    assert form.cleaned_data["pieza"] == "soporte.stl"


def test_form_acepta_3mf(petg_gris):
    datos = {
        "cliente": "Ana",
        "pieza": "caja.3mf",
        "material": petg_gris.pk,
        "cantidad": 1,
    }
    assert PedidoForm(data=datos).is_valid()


def test_form_rechaza_pdf(petg_gris):
    datos = {
        "cliente": "Ana",
        "pieza": "soporte.pdf",
        "material": petg_gris.pk,
        "cantidad": 1,
    }
    form = PedidoForm(data=datos)
    assert not form.is_valid()
    assert form.errors["pieza"] == ["La pieza debe ser un archivo .stl o .3mf."]


def test_form_rechaza_mas_de_50_piezas(petg_gris):
    datos = {
        "cliente": "Ana",
        "pieza": "a.stl",
        "material": petg_gris.pk,
        "cantidad": 80,
    }
    form = PedidoForm(data=datos)
    assert not form.is_valid()
    assert form.errors["cantidad"] == ["Un pedido no puede tener más de 50 piezas."]


# --- Páginas ------------------------------------------------------------------


def test_lista_de_pedidos(client, marta):
    response = client.get("/pedidos/")
    assertContains(
        response,
        "Cliente: Marta, Pieza: 0005.stl - Material: PETG Gris - Cantidad: 6 und",
    )


def test_lista_ordenada_del_mas_nuevo_al_mas_viejo(client, marta, irisas):
    ayer = timezone.now() - timedelta(days=1)
    Pedido.objects.filter(pk=marta.pk).update(fecha=ayer)
    html = client.get("/pedidos/").content.decode()
    assert html.index("Irisas") < html.index("Marta")


def test_lista_vacia(client):
    response = client.get("/pedidos/")
    assertContains(response, "No hay pedidos pendientes.")


# --- Crear --------------------------------------------------------------------


def test_formulario_nuevo_abre(client):
    response = client.get("/pedidos/nuevo/")
    assertContains(response, "Nuevo pedido")
    assertContains(response, "csrfmiddlewaretoken")


def test_crear_pedido(client, petg_gris):
    datos = {
        "cliente": "laura gomez",
        "pieza": "Soporte.STL",
        "material": petg_gris.pk,
        "cantidad": 4,
    }
    response = client.post("/pedidos/nuevo/", datos)
    assert response.status_code == 302
    assert response.url == "/pedidos/"
    assert Pedido.objects.filter(cliente="Laura Gomez", pieza="soporte.stl").exists()


def test_mensaje_al_crear(client, petg_gris):
    datos = {
        "cliente": "laura gomez",
        "pieza": "Soporte.STL",
        "material": petg_gris.pk,
        "cantidad": 4,
    }
    response = client.post("/pedidos/nuevo/", datos, follow=True)
    assertContains(response, "Pedido Laura Gomez - soporte.stl creado.")


def test_no_crea_pedido_con_pdf(client, petg_gris):
    datos = {
        "cliente": "Ana",
        "pieza": "soporte.pdf",
        "material": petg_gris.pk,
        "cantidad": 1,
    }
    response = client.post("/pedidos/nuevo/", datos)
    assertContains(response, "La pieza debe ser un archivo .stl o .3mf.")
    assert Pedido.objects.count() == 0


# --- Editar -------------------------------------------------------------------


def test_editar_abre_con_los_datos(client, marta):
    response = client.get(f"/pedidos/{marta.pk}/editar/")
    assertContains(response, "Editar pedido")
    assertContains(response, 'value="6"')


def test_editar_muestra_el_pedido_en_el_titulo(client, marta):
    response = client.get(f"/pedidos/{marta.pk}/editar/")
    assertContains(response, "Editar pedido: Marta - 0005.stl")


def test_editar_guarda_la_cantidad_sin_cambiar_la_fecha(client, marta, petg_gris):
    fecha_antes = marta.fecha
    datos = {
        "cliente": "Marta",
        "pieza": "0005.stl",
        "material": petg_gris.pk,
        "cantidad": 7,
    }
    response = client.post(f"/pedidos/{marta.pk}/editar/", datos)
    assert response.status_code == 302
    assert response.url == "/pedidos/"
    marta.refresh_from_db()
    assert marta.cantidad == 7
    assert marta.fecha == fecha_antes
    assert Pedido.objects.count() == 1


def test_mensaje_al_editar(client, marta, petg_gris):
    datos = {
        "cliente": "Marta",
        "pieza": "0005.stl",
        "material": petg_gris.pk,
        "cantidad": 7,
    }
    response = client.post(f"/pedidos/{marta.pk}/editar/", datos, follow=True)
    assertContains(response, "Pedido Marta - 0005.stl actualizado.")


def test_pedido_que_no_existe(client):
    response = client.get("/pedidos/99/editar/")
    assert response.status_code == 404


def test_url_con_texto_da_404(client):
    response = client.get("/pedidos/abc/editar/")
    assert response.status_code == 404


# --- Borrar -------------------------------------------------------------------


def test_confirmacion_de_borrado(client, irisas):
    response = client.get(f"/pedidos/{irisas.pk}/borrar/")
    assertContains(response, "¿Seguro que quieres borrar Irisas - 0008.stl?")


def test_get_no_borra(client, irisas):
    client.get(f"/pedidos/{irisas.pk}/borrar/")
    assert Pedido.objects.filter(pk=irisas.pk).exists()


def test_post_borra(client, irisas):
    response = client.post(f"/pedidos/{irisas.pk}/borrar/")
    assert response.status_code == 302
    assert response.url == "/pedidos/"
    assert not Pedido.objects.filter(pk=irisas.pk).exists()


def test_mensaje_al_borrar(client, irisas):
    response = client.post(f"/pedidos/{irisas.pk}/borrar/", follow=True)
    assertContains(response, "Pedido Irisas - 0008.stl borrado.")


def test_material_cuenta_un_pedido_menos(client, marta, irisas):
    client.post(f"/pedidos/{irisas.pk}/borrar/")
    response = client.get("/inventario/materiales/")
    assertContains(response, "PETG Gris - 700 g - Pedidos: 1")


# --- Admin --------------------------------------------------------------------


def test_admin_busca_pedidos_por_material(admin_client, marta, pla_blanco):
    Pedido.objects.create(cliente="Kevin", pieza="0006.stl", material=pla_blanco)
    response = admin_client.get("/admin/pedidos/pedido/?q=PETG")
    assertContains(response, "Marta")
    assertNotContains(response, "Kevin")


# --- Clase 6: la lista es una ListView ------------------------------------------


def test_lista_tiene_su_titulo(client):
    assertContains(client.get("/pedidos/"), "Pedidos del taller")


def test_lista_es_una_listview():
    vista = getattr(resolve("/pedidos/").func, "view_class", None)
    mensaje = "La lista de pedidos todavía es una vista de función"
    assert vista is not None and issubclass(vista, ListView), mensaje


# --- Clase 7: crear y editar son vistas de clase ----------------------------------


def test_crear_es_una_createview():
    vista = getattr(resolve("/pedidos/nuevo/").func, "view_class", None)
    mensaje = "Crear pedido todavía es una vista de función"
    assert vista is not None and issubclass(vista, CreateView), mensaje


def test_editar_es_una_updateview():
    vista = getattr(resolve("/pedidos/1/editar/").func, "view_class", None)
    mensaje = "Editar pedido todavía es una vista de función"
    assert vista is not None and issubclass(vista, UpdateView), mensaje


# --- Clase 8: borrar es una vista de clase ----------------------------------------


def test_borrar_es_una_deleteview():
    vista = getattr(resolve("/pedidos/1/borrar/").func, "view_class", None)
    mensaje = "Borrar pedido todavía es una vista de función"
    assert vista is not None and issubclass(vista, DeleteView), mensaje


def test_titulo_de_nuevo_pedido_sin_dos_puntos(client):
    response = client.get("/pedidos/nuevo/")
    assertNotContains(response, "Nuevo pedido:")
