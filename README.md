# Fase 3: Formularios, CRUD, validación, tests y vistas basadas en clases

Verificado con Django 6.1.3, Python 3.15.2, uv 0.13.10, Ruff 0.17.6, pytest 9.2.0 y pytest-django 4.14.0.

Gestor de inventario y pedidos para el taller de impresión 3D **VHAJ**. Este repositorio es la Fase 3 del curso de Django. El proyecto de la Fase 2 ahora crea, edita y borra materiales y pedidos desde la web, con formularios, validación y mensajes. Además tiene tests automáticos, y sus vistas están escritas como clases.

## Cómo ejecutar el proyecto

Necesitas [uv](https://docs.astral.sh/uv/). uv descarga Python 3.15 solo, según el archivo `.python-version`.

Después de clonar el repositorio, desde la carpeta `fase3`:

```bash
uv sync                              # crea el entorno e instala Django, Ruff y pytest
uv run manage.py migrate             # crea la base de datos
uv run manage.py createsuperuser     # usuario para el admin
uv run manage.py runserver
```

`db.sqlite3` no está en el repositorio, así que la base de datos arranca vacía. Los materiales y los pedidos se crean desde la web o desde el admin.

Para revisar el código:

```bash
uv run pytest                        # tests: debe terminar en "63 passed"
uv run ruff check .                  # linter
uv run ruff format --check .         # formato
```

| Dirección | Qué hace |
|---|---|
| `/inventario/` | Inicio del inventario |
| `/inventario/materiales/` | Lista de materiales, ordenados por nombre y color |
| `/inventario/materiales/nuevo/` | Crear un material |
| `/inventario/materiales/<id>/editar/` | Editar un material |
| `/inventario/materiales/<id>/borrar/` | Borrar un material, si ningún pedido lo usa |
| `/pedidos/` | Lista de pedidos, del más nuevo al más viejo |
| `/pedidos/nuevo/` | Crear un pedido |
| `/pedidos/<id>/editar/` | Editar un pedido |
| `/pedidos/<id>/borrar/` | Borrar un pedido |
| `/admin/` | Panel de administración |

## Estructura

```
fase3/
├── config/          configuración del proyecto (settings.py, urls.py)
├── inventario/      app de materiales: modelo, formulario, vistas, templates y tests
├── pedidos/         app de pedidos: modelo, formulario, vistas, templates y tests
├── templates/       base.html, con el menú y los mensajes
├── conftest.py      datos de prueba que comparten los tests
├── pyproject.toml   dependencias y configuración de Ruff y pytest
└── manage.py
```

## Contenido

| Clase | Tema |
|---|---|
| 0 | Proyecto nuevo desde GitHub y Ruff |
| 1 | Crear, editar y borrar con el ORM |
| 2 | Formularios con `ModelForm` |
| 3 | Editar y borrar desde la web |
| 4 | Validación y mensajes al usuario |
| 5 | Tests con pytest: correrlos y leerlos |
| 6 | Vistas basadas en clases, parte 1: `ListView` |
| 7 | Vistas basadas en clases, parte 2: `CreateView` y `UpdateView` |
| 8 | Vistas basadas en clases, parte 3: `DeleteView` y mensajes |

En las Clases 2 a 4 las vistas se escriben como funciones. En las Clases 6 a 8 se reescriben como vistas de clase, y así quedó el código de este repositorio.

---

## Clase 0: Proyecto nuevo desde GitHub y Ruff

### 1. Conceptos

| Concepto | Qué es y para qué sirve |
|---|---|
| **`git clone`** | Descarga un repositorio completo de GitHub: el código y todo su historial de commits. |
| **Remoto (`origin`)** | La dirección del repositorio en GitHub a la que hace push tu carpeta. Al clonar, `origin` apunta al repositorio original. |
| **`git remote set-url`** | Cambia la dirección de un remoto. Sirve para que `fase3` suba a su propio repositorio. |
| **Linter** | Revisa el código sin ejecutarlo y avisa de errores probables: imports sin usar, nombres no definidos, malas prácticas. |
| **Formateador** | Reescribe el código con un estilo uniforme (comillas, espacios, saltos de línea) sin cambiar lo que hace. |
| **Ruff** | Linter y formateador de Python en una sola herramienta. Cada tipo de aviso es una regla con un código: `F401`, `RUF012`, `DJ012`… |
| **Dependencia de desarrollo** | Una herramienta que usas para programar, pero que la app no necesita para funcionar. Va en el grupo `dev` de `pyproject.toml`. |

### 2. Clonar un proyecto de GitHub

**Para tu cuaderno**

```bash
git clone https://github.com/andfelipeme/django-fase2.git fase3
git remote -v
git remote set-url origin https://github.com/andfelipeme/django-fase3.git
```

- Antes de clonar, sube todo lo pendiente: el clon solo trae lo que está en GitHub.
- El repositorio nuevo de GitHub se crea vacío, sin README, `.gitignore` ni licencia.
- Cambia `origin` antes del primer push. Si no, el push se va al repositorio viejo, y Git no avisa.

### 3. Levantar el proyecto clonado

**Para tu cuaderno**

```bash
uv sync
uv run manage.py migrate
uv run manage.py createsuperuser
```

- Un clon no trae `.venv` ni `db.sqlite3`, porque están en `.gitignore`.
- `migrate` reconstruye la base de datos desde las migraciones: 22 en total, las 18 de Django y las 4 propias.

### 4. Ruff: revisar y formatear

**Para tu cuaderno**

```bash
uv add --dev ruff
uv run ruff check .
uv run ruff check . --fix
uv run ruff format .
```

- Como dependencia de desarrollo, la versión de Ruff queda fija en `uv.lock`.
- Los avisos marcados con `[*]` son los que `--fix` arregla solo.
- Primero `check --fix` y después `format`.

### 5. Configurar Ruff para Django

**Para tu cuaderno**

```toml
[tool.ruff]
extend-exclude = ["*/migrations/*"]

[tool.ruff.lint]
extend-select = ["DJ", "I"]
ignore = ["RUF012"]
```

- `extend-exclude`: las migraciones las genera Django y no se revisan.
- `DJ`: las reglas de Django. Por ejemplo, `DJ012` revisa el orden del modelo, `DJ008` avisa de un modelo sin `__str__` y `DJ001` de un `null=True` en un `CharField`.
- `I`: el orden de los imports (`I001`).
- `RUF012` se apaga porque las listas de configuración de Django (`list_display`, `fields`…) son el estilo oficial.
- Desde la versión 0.16, Ruff activa 413 reglas por defecto.

### 6. Commit y primer push

**Para tu cuaderno**

```bash
git add .
git commit -m "chore: inicia la fase 3 y configura Ruff"
git push -u origin main
```

- `chore:` es el prefijo para configuración o mantenimiento. También están `feat:` y `docs:`.
- `-u` vincula la rama con la de GitHub. Después basta con `git push`.

### Si vienes de Laravel

| Laravel | Django |
|---|---|
| `git clone` + `composer install` | `git clone` + `uv sync` |
| `cp .env.example .env` + `php artisan migrate` | `uv run manage.py migrate` |
| `php artisan make:filament-user` (o un seeder) | `uv run manage.py createsuperuser` |
| Laravel Pint: `./vendor/bin/pint` | `uv run ruff format .` |
| PHPStan / Larastan | `uv run ruff check .` |
| `require-dev` en `composer.json` | `[dependency-groups] dev` en `pyproject.toml` |
| `pint.json` | `[tool.ruff]` en `pyproject.toml` |

### Errores típicos

| Qué hiciste mal | Qué te dice la herramienta |
|---|---|
| Clonaste sin hacer push del repositorio anterior | **Sin error**: en `git log` falta tu último commit |
| Creaste el repositorio de GitHub con README | `! [rejected] main -> main (fetch first)` y `Updates were rejected because the remote contains work that you do not have locally.` |
| No hiciste `git remote set-url` | **Sin error**: el push va al repositorio de la Fase 2 |
| La URL del remoto está mal escrita o el repositorio no existe | `remote: Repository not found.` |
| `runserver` antes de `migrate` | `You have 22 unapplied migration(s). Your project may not work properly until you apply the migrations...` |
| Código de regla sin comillas: `ignore = [RUF012]` | `TOML parse error ... string values must be quoted` |
| Código de regla mal escrito: `"RUF12"` | `Unknown rule selector 'RUF12' in 'ignore'` |
| Orden del modelo cambiado | `DJ012 ... Magic method should come before custom method` |

---

## Clase 1: Crear, editar y borrar con el ORM

### 1. Conceptos

| Concepto | Qué es y para qué sirve |
|---|---|
| **CRUD** | Crear, leer, actualizar y borrar: las cuatro operaciones con datos. |
| **Instancia** | Un objeto del modelo en la memoria de Python. Es un registro que todavía puede no estar en la base de datos. |
| **`save()`** | Guarda la instancia: crea el registro si es nuevo, o actualiza el que ya existe. |
| **`create()`** | Crea la instancia y la guarda en un solo paso. |
| **`update()`** | Cambia muchos registros con una sola consulta. |
| **`delete()`** | Borra un registro, o todos los registros de un QuerySet. |

### 2. Crear: instancia + `save()`

**Para tu cuaderno**

```python
>>> m = Material(nombre="PLA", color="Blanco", cantidad=1000)
>>> m.id
>>> m.save()
>>> m.id
1
```

- Django no toca la base de datos hasta que llamas a `save()`. Antes de eso, `m.id` está vacío.
- `save()` no devuelve nada.

### 3. Crear en un paso: `create()`

**Para tu cuaderno**

```python
>>> abs_negro = Material.objects.create(nombre="ABS", color="Negro", cantidad=1000)
>>> abs_negro.id
2
```

- `create()` crea y guarda, y devuelve el objeto.

### 4. Crear con relación

**Para tu cuaderno**

```python
Pedido.objects.create(cliente="Pepito", pieza="0001.stl", material=m, cantidad=2)
Pedido.objects.create(cliente="Juan", pieza="0002.stl", material_id=2, cantidad=3)
```

- La `ForeignKey` se llena con el objeto (`material=m`) o con su id (`material_id=2`).
- `fecha` no se escribe, porque `auto_now_add` la pone sola. Se guarda en UTC: las 10:53 UTC son las 05:53 en Bogotá.

### 5. Editar un registro

**Para tu cuaderno**

```python
m.cantidad = 950
m.save()
```

- Cambias el atributo y guardas, y `save()` hace un `UPDATE`.

### 6. Editar varios a la vez: `update()`

**Para tu cuaderno**

```python
>>> Material.objects.filter(nombre="PLA").update(cantidad=900)
1
>>> m.refresh_from_db()
```

- `update()` devuelve cuántos registros encontró. Míralo siempre: sin `filter()` cambia **todos**.
- No ejecuta `save()` ni cambia tus variables. Para releer el registro, usa `refresh_from_db()`.

### 7. Borrar: `delete()`

**Para tu cuaderno**

```python
>>> prueba.delete()
(1, {'inventario.Material': 1})
>>> Pedido.objects.filter(cliente="Juan").delete()
(1, {'pedidos.Pedido': 1})
```

- `delete()` devuelve una tupla con lo que borró. Si el filtro no encuentra nada, devuelve `(0, {})`.
- La instancia de Python sigue teniendo sus datos, pero su `id` queda vacío.
- `PROTECT` impide borrar un material que un pedido está usando: `ProtectedError`.

### 8. Lo que `save()` no revisa

**Para tu cuaderno**

```python
>>> Material.objects.create(nombre="", color="", cantidad=0)
<Material:  >
>>> Material.objects.create(nombre="PETG", color="Rojo", cantidad=-5)
IntegrityError: CHECK constraint failed: cantidad
```

- `save()` no valida los campos: los formularios sí.
- La base de datos solo frena lo que viola sus reglas, como `NOT NULL` o `CHECK`.

### Si vienes de Laravel

| Laravel | Django |
|---|---|
| `$m = new Material(); $m->nombre = 'PLA'; $m->save();` | `m = Material(nombre="PLA")` y luego `m.save()` |
| `Material::create([...])` (necesita `$fillable`) | `Material.objects.create(...)` |
| `'material_id' => 1` | `material_id=1` o `material=objeto` |
| `Material::where('nombre', 'PLA')->update([...])` | `Material.objects.filter(nombre="PLA").update(...)` |
| `$m->refresh()` | `m.refresh_from_db()` |
| `$m->delete()` | `m.delete()` |

### Errores típicos

| Qué hiciste mal | Qué te dice Django |
|---|---|
| Campo mal escrito: `colr="Verde"` | `TypeError: Material() got unexpected keyword arguments: 'colr'` |
| Texto en la relación: `material="PLA"` | `ValueError: Cannot assign "'PLA'": "Pedido.material" must be a "Material" instance.` |
| Pedido sin material | `IntegrityError: NOT NULL constraint failed: pedidos_pedido.material_id` |
| Cantidad negativa | `IntegrityError: CHECK constraint failed: cantidad` |
| Borrar un material que tiene pedidos | `ProtectedError: ("Cannot delete some instances of model 'Material' because they are referenced through protected foreign keys: 'Pedido.material'.", {...})` |
| Creaste la instancia y olvidaste `save()` | **Sin error**: el registro no existe |
| Después de `update()` la variable muestra el valor viejo | **Sin error**: usa `refresh_from_db()` |

---

## Clase 2: Formularios con `ModelForm`

### 1. Conceptos

| Concepto | Qué es y para qué sirve |
|---|---|
| **GET y POST** | **GET** pide ver algo, como abrir el formulario. **POST** envía datos para guardar, como el botón Guardar. |
| **`ModelForm`** | Un formulario que Django arma a partir de un modelo: los campos, sus tipos y su validación salen del modelo. |
| **`is_valid()`** | Revisa los datos enviados. Devuelve `True` si todo está bien, y si no, prepara los mensajes de error. |
| **CSRF** | Un ataque en el que otra página envía formularios a la tuya sin que el usuario lo sepa. Django lo bloquea con un código oculto en cada formulario. |
| **`redirect()`** | Después de guardar, manda al navegador a otra página. Así, si recargas, no se guarda dos veces. |

### 2. El formulario: `forms.py`

**Para tu cuaderno**

```python
from django import forms

from .models import Material


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ["nombre", "color", "cantidad"]
```

- Los campos se escriben siempre en `fields`. Ruff marca `"__all__"` (`DJ007`) y `exclude` (`DJ006`).
- Los campos no editables, como `fecha` con `auto_now_add`, no van en el formulario.

### 3. La vista: GET y POST

**Para tu cuaderno**

```python
def nuevo_material(request):
    if request.method == "POST":
        form = MaterialForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inventario:materiales")
    else:
        form = MaterialForm()
    return render(request, "inventario/material_form.html", {"form": form})
```

- **GET:** formulario vacío.
- **POST válido:** se guarda y redirige.
- **POST con errores:** vuelve el mismo formulario, con tus datos y los mensajes de error.

### 4. La URL

**Para tu cuaderno**

```python
path("materiales/nuevo/", views.nuevo_material, name="nuevo_material"),
```

### 5. El template

**Para tu cuaderno**

```html
<form method="post">
    {% csrf_token %}
    {{ form }}
    <button type="submit">Guardar</button>
</form>
```

- Todo formulario POST lleva `{% csrf_token %}`.
- `{{ form }}` dibuja los campos con `maxlength`, `min`, `required` y el valor por defecto, todo sacado del modelo.

### 6. Dos capas de validación

**Para tu cuaderno**

| Dato enviado | Mensaje de Django |
|---|---|
| Nombre vacío | `Este campo es obligatorio.` |
| Cantidad `-3` | `Asegúrese de que este valor sea mayor o igual a 0.` |
| Nombre de 60 letras | `Asegúrese de que este valor tenga como máximo 50 caracteres (tiene 60).` |
| Cantidad `abc` | `Ingrese un número entero.` |

- El navegador valida primero, pero la validación que cuenta es la de Django, en el servidor.

### Si vienes de Laravel

| Laravel | Django |
|---|---|
| `Route::get` + `Route::post` | Una sola vista con `if request.method == "POST":` |
| `$request->validate([...])` o un Form Request | `ModelForm` + `form.is_valid()` |
| `Material::create($request->validated())` | `form.save()` |
| `@csrf` | `{% csrf_token %}` |
| `return redirect()->route('materiales')` | `return redirect("inventario:materiales")` |
| `old('nombre')` y `@error('nombre')` | Automático: el formulario vuelve con tus datos y sus errores |

### Errores típicos

| Qué hiciste mal | Qué te dice Django |
|---|---|
| Olvidaste `{% csrf_token %}` | `Prohibido (403) Verificación CSRF fallida. Solicitud abortada.` |
| `MaterialForm()` en el POST, sin `request.POST` | **Sin error**: el formulario vuelve vacío y no se guarda nada |
| `form method="get"` | **Sin error**: no se guarda nada y los datos aparecen en la URL |
| `Meta` sin `fields` | `ImproperlyConfigured: Creating a ModelForm without either the 'fields' attribute or the 'exclude' attribute is prohibited; form MaterialForm needs updating.` |
| Nombre mal escrito en `redirect()` | `NoReverseMatch: Reverse for 'material' not found.` Ojo: el registro **ya se guardó** |
| Un campo no editable en `fields`, como `"fecha"` | `FieldError: 'fecha' cannot be specified for Pedido model form as it is a non-editable field` |

---

## Clase 3: Editar y borrar desde la web

### 1. Conceptos

| Concepto | Qué es y para qué sirve |
|---|---|
| **Parámetro de URL** | Una parte de la URL que cambia, como el número en `/materiales/8/editar/`. Django la captura y se la pasa a la vista. |
| **`pk`** | La clave primaria (*primary key*) del registro. En tus modelos es el `id`. |
| **`get_object_or_404()`** | Trae un registro y, si no existe, muestra la página 404 en vez de un error 500. |
| **`instance=`** | Le dice al `ModelForm` qué registro editar. Sin `instance`, el formulario crea uno nuevo. |
| **`{% if %}`** | Muestra una parte del template solo si se cumple una condición. |

### 2. URLs con parámetro

**Para tu cuaderno**

```python
path("materiales/<int:pk>/editar/", views.editar_material, name="editar_material")
```

- `<int:pk>` captura el número de la URL y se lo pasa a la vista como `pk`.
- Con texto, como `/abc/`, la URL no coincide y da 404.

### 3. Editar: `get_object_or_404()` + `instance=`

**Para tu cuaderno**

```python
def editar_material(request, pk):
    material = get_object_or_404(Material, pk=pk)
    if request.method == "POST":
        form = MaterialForm(request.POST, instance=material)
        if form.is_valid():
            form.save()
            return redirect("inventario:materiales")
    else:
        form = MaterialForm(instance=material)
    return render(request, "inventario/material_form.html", {"form": form})
```

- Es igual a la vista de crear, más `get_object_or_404()` y `instance=` en las dos ramas.

### 4. Borrar con confirmación

**Para tu cuaderno**

```python
def borrar_material(request, pk):
    material = get_object_or_404(Material, pk=pk)
    en_uso = material.pedido_set.exists()
    if request.method == "POST" and not en_uso:
        material.delete()
        return redirect("inventario:materiales")
    return render(request, "inventario/material_confirmar_borrar.html", {...})
```

```html
{% if condicion %} ... {% else %} ... {% endif %}
<form method="post">{% csrf_token %}<button type="submit">Sí, borrar</button></form>
```

- Se borra solo por POST, desde una página de confirmación. GET nunca cambia datos.
- Revisa `PROTECT` antes de llamar a `delete()`.

### 5. Enlaces con parámetro

**Para tu cuaderno**

```html
<a href="{% url 'inventario:editar_material' material.pk %}">Editar</a>
```

- El valor que pones después del nombre llena el `<int:pk>` de la URL.

### Si vienes de Laravel

| Laravel | Django |
|---|---|
| `Route::get('/materiales/{material}/edit', ...)` | `path("materiales/<int:pk>/editar/", ...)` |
| *Route model binding* o `Material::findOrFail($id)` | `get_object_or_404(Material, pk=pk)` |
| `$material->update($request->validated())` | `MaterialForm(request.POST, instance=material)` + `form.save()` |
| `route('materiales.edit', $material)` | `{% url 'inventario:editar_material' material.pk %}` |
| `Route::delete(...)` + `@method('DELETE')` | Una URL `borrar/` con un formulario POST de confirmación |
| `@if ... @else ... @endif` | `{% if %} ... {% else %} ... {% endif %}` |

### Errores típicos

| Qué hiciste mal | Qué te dice Django |
|---|---|
| Olvidaste `instance=` en el POST | **Sin error**: se crea un registro nuevo en vez de editar el que abriste |
| La vista no recibe `pk` | `TypeError: editar_material() got an unexpected keyword argument 'pk'` |
| `{% url %}` sin el valor | `NoReverseMatch: Reverse for 'editar_material' with no arguments not found.` |
| `Material.objects.get(pk=pk)` en vez de `get_object_or_404` | Error 500: `Material matching query does not exist.` |
| Borrar un material en uso sin revisar `en_uso` | Error 500: `ProtectedError: ...` |
| La URL sin `int:` | Error 500 con texto: `Field 'id' expected a number but got 'abc'.` |
| Un `id` que no existe | `Page not found (404)` y `No Material matches the given query.` |

---

## Clase 4: Validación y mensajes al usuario

### 1. Conceptos

| Concepto | Qué es y para qué sirve |
|---|---|
| **Validación propia** | Reglas de tu negocio que Django no conoce, como "el color solo lleva letras". |
| **`cleaned_data`** | El diccionario del formulario con los datos ya convertidos y validados. |
| **`clean_<campo>()`** | Un método del formulario para limpiar o validar un campo concreto. |
| **`ValidationError`** | La excepción que marca un dato como inválido. Su texto sale como error en el formulario. |
| **`UniqueConstraint`** | Una regla en la base de datos: esos campos no se pueden repetir juntos. |
| **Mensajes (`messages`)** | Avisos que se muestran **una sola vez**, en la página siguiente: "Material creado". |

### 2. Limpiar un campo: `clean_nombre()`

**Para tu cuaderno**

```python
def clean_nombre(self):
    nombre = self.cleaned_data["nombre"]
    return nombre.upper()
```

- `clean_<campo>()` lee de `self.cleaned_data` y **siempre** devuelve el valor limpio.
- Los espacios del principio y del final ya vienen quitados.

### 3. Validar un campo: `clean_color()` + `ValidationError`

**Para tu cuaderno**

```python
from django.core.exceptions import ValidationError

def clean_color(self):
    color = self.cleaned_data["color"]
    if not color.replace(" ", "").isalpha():
        raise ValidationError("El color solo puede tener letras.")
    return color.capitalize()
```

- Para rechazar un dato: `raise ValidationError("mensaje")`. Si el dato es válido, se devuelve.

### 4. Una regla en la base de datos: `UniqueConstraint`

**Para tu cuaderno**

```python
class Meta:
    constraints = [
        models.UniqueConstraint(
            fields=["nombre", "color"],
            name="material_unico",
            violation_error_message="Ya existe un material con ese nombre y color.",
        ),
    ]
```

- Las reglas de "no repetir" van en el modelo, porque así protegen todo: los formularios, el admin y el `shell`. Después del cambio: `makemigrations` y `migrate`.
- El `ModelForm` las valida solo y muestra el mensaje. Primero se limpian los datos y después se revisa la regla.

### 5. Mensajes al usuario

**Para tu cuaderno**

```python
from django.contrib import messages

objeto = form.save()
messages.success(request, f"Material {objeto} creado.")
return redirect(...)
```

```html
{% if messages %}
    {% for message in messages %}{{ message }}{% endfor %}
{% endif %}
```

- El mensaje se agrega antes del `redirect` y se muestra una sola vez, en la página siguiente.
- El bloque va en `base.html` para que funcione en todas las páginas.
- Tipos: `success`, `info`, `warning` y `error`.

### Si vienes de Laravel

| Laravel | Django |
|---|---|
| Reglas en `$request->validate([...])` | `clean_<campo>()` + `ValidationError` |
| `prepareForValidation()` para normalizar datos | `clean_<campo>()` que devuelve el valor limpio |
| `$table->unique([...])` + `Rule::unique(...)` | `UniqueConstraint`: una sola regla para la base de datos y para la validación |
| `return redirect(...)->with('success', '...')` | `messages.success(request, "...")` + `redirect(...)` |
| `@if (session('success'))` | `{% if messages %}{% for message in messages %}` |

### Errores típicos

| Qué hiciste mal | Qué te dice Django |
|---|---|
| `clean_<campo>()` sin `return` | `Este campo no puede ser nulo.` debajo del campo, aunque lo escribiste |
| Clave mal escrita: `self.cleaned_data["colr"]` | Error 500: `KeyError: 'colr'` |
| Nombre del método mal escrito: `clean_colr()` | **Sin error**: Django nunca lo llama |
| `form.save()` sin guardarlo en una variable y usarlo en el mensaje | Error 500: `NameError`. Ojo: el registro **ya se guardó** |
| `migrate` con datos repetidos en la tabla | `IntegrityError: UNIQUE constraint failed: ...` |
| Olvidaste el bloque de mensajes en `base.html` | **Sin error**: los mensajes no se ven |

---

## Clase 5: Tests con pytest: correrlos y leerlos

Los tests de este repositorio los escribió Claude, el profesor del curso. Yo los corro y leo el resultado.

### 1. Conceptos

| Concepto | Qué es y para qué sirve |
|---|---|
| **Test** | Código que usa tu código y comprueba que hace lo que debe. Reemplaza las pruebas a mano en el navegador. |
| **pytest** | La herramienta que encuentra los tests, los corre y dice cuáles pasan y cuáles fallan. |
| **pytest-django** | Un plugin de pytest para Django: carga la configuración y crea una base de datos de prueba. |
| **Base de datos de prueba** | Una base aparte y vacía que existe solo mientras corren los tests. `db.sqlite3` no se toca. |

### 2. Instalar y configurar

**Para tu cuaderno**

```bash
uv add --dev pytest pytest-django
```

```toml
[tool.pytest]
DJANGO_SETTINGS_MODULE = "config.settings"
python_files = ["tests.py", "test_*.py", "*_tests.py"]
```

- `[tool.pytest]` es el formato de pytest 9. En tutoriales viejos sale `[tool.pytest.ini_options]`, que también funciona, pero no se pueden usar las dos secciones a la vez.
- `python_files` hace falta porque los tests de Django van en `tests.py`.

### 3. Correr y leer los tests

**Para tu cuaderno**

```bash
uv run pytest            # todos
uv run pytest -v         # cada test con su nombre
uv run pytest pedidos    # solo una app
```

| Símbolo | Significa |
|---|---|
| `.` | El test pasó |
| `F` | El test falló |
| `s` | Test saltado (pendiente) |

- Cuando un test falla, la línea que empieza con `>` es la que falló, y las líneas `E` muestran lo esperado y lo que llegó.

### 4. Dónde están los tests

**Para tu cuaderno**

- `conftest.py`: los datos de prueba que piden los tests (PLA Blanco, PETG Gris y los pedidos de Marta e Irisas).
- `inventario/tests.py` y `pedidos/tests.py`: el modelo, el formulario, las páginas, crear, editar y borrar, los mensajes y el admin, más una sección por cada clase de vistas basadas en clases.
- La base de prueba empieza vacía, y lo que crea cada test se deshace al terminar.

### Si vienes de Laravel

| Laravel | Django |
|---|---|
| `composer require --dev pestphp/pest` | `uv add --dev pytest pytest-django` |
| `phpunit.xml` | `[tool.pytest]` en `pyproject.toml` |
| `php artisan test` | `uv run pytest` |
| `use RefreshDatabase;` | La base de prueba se deshace después de cada test |

### Errores típicos

| Qué pasó | Qué te dice pytest |
|---|---|
| Falta `DJANGO_SETTINGS_MODULE` | `ImproperlyConfigured: Requested setting INSTALLED_APPS, but settings are not configured.` |
| Falta `python_files` | **Sin error**: `no tests ran`, porque pytest no busca en `tests.py` |
| El texto que espera el test no es idéntico al de la app | `AssertionError: False is not true : Couldn't find 'Material NYLON Natural creado exitosamente.' in the following response` |

---

## Clase 6: Vistas basadas en clases, parte 1: `ListView`

### 1. Conceptos

| Concepto | Qué es y para qué sirve |
|---|---|
| **Vista basada en clases** | Una vista escrita como clase en vez de como función. Django trae clases listas para lo de siempre (listar, crear, editar y borrar), y tú solo les dices qué datos usar. |
| **`as_view()`** | Convierte la clase en una función que la URL puede usar. Va en `urls.py`. |
| **`ListView`** | La vista que trae Django para mostrar una lista de registros de un modelo. |

### 2. Qué es una vista basada en clases

**Para tu cuaderno**

```python
class MaterialListView(ListView):
    model = Material
```

- Con una función dices **cómo** hacerlo. Con una clase dices **qué** usar, y Django hace el resto.

### 3. `ListView` y sus atributos

**Para tu cuaderno**

```python
from django.views.generic import ListView

class MaterialListView(ListView):
    model = Material
    ordering = ["nombre", "color"]
    template_name = "inventario/materiales.html"
    context_object_name = "materiales"
    extra_context = {"titulo": "Materiales del taller"}
```

| Atributo | Qué le dice a la vista | En la función era |
|---|---|---|
| `model` | De qué modelo es la lista | `Material.objects` |
| `ordering` | El orden, igual que en `order_by()` | `.order_by("nombre", "color")` |
| `template_name` | Qué template usar | El segundo argumento de `render()` |
| `context_object_name` | Con qué nombre llega la lista al template | `"materiales": lista` |
| `extra_context` | Datos extra para el template | `"titulo": "..."` |

- Sin `template_name`, Django busca `app/modelo_list.html`.
- Sin `context_object_name`, la lista se llama `modelo_list`.

### 4. `as_view()` en la URL

**Para tu cuaderno**

```python
path("materiales/", views.MaterialListView.as_view(), name="materiales")
```

- Una vista de clase siempre va con `.as_view()` en la URL, con los paréntesis.
- El `name` no cambia, así que los `{% url %}` y los `redirect()` siguen funcionando.

### Si vienes de Laravel

| Laravel | Django |
|---|---|
| Un controlador `MaterialController` con el método `index()` | Una clase por acción: `MaterialListView(ListView)` |
| `Route::get('/materiales', [MaterialController::class, 'index'])` | `path("materiales/", views.MaterialListView.as_view())` |
| `Material::orderBy('nombre')->orderBy('color')->get()` | `ordering = ["nombre", "color"]` |

### Errores típicos

| Qué hiciste mal | Qué te dice Django |
|---|---|
| La clase sin `.as_view()` en la URL | `(urls.E009) ... has an invalid view, pass MaterialListView.as_view() instead of MaterialListView.` |
| `.as_view` sin paréntesis | Error 500: `TypeError: View.as_view() takes 1 positional argument but 2 were given` |
| Sin `template_name` | Error 500: `TemplateDoesNotExist: inventario/material_list.html` |
| Sin `context_object_name` | **Sin error**: la página dice `No hay materiales registrados.` aunque haya materiales |
| Sin `extra_context` | **Sin error**: la página sale sin título |

---

## Clase 7: Vistas basadas en clases, parte 2: `CreateView` y `UpdateView`

### 1. Conceptos

| Concepto | Qué es y para qué sirve |
|---|---|
| **`CreateView`** | La vista de Django para crear un registro con un formulario. Muestra el formulario vacío, lo valida y lo guarda. |
| **`UpdateView`** | Igual que `CreateView`, pero para editar un registro que ya existe. Lo busca por el `pk` de la URL. |
| **`reverse_lazy()`** | Convierte el nombre de una URL en su dirección, igual que `{% url %}`, pero espera a que las URLs estén cargadas. Se usa en atributos de clase, como `success_url`. |

### 2. `CreateView`

**Para tu cuaderno**

```python
class MaterialCreateView(CreateView):
    model = Material
    form_class = MaterialForm
    success_url = reverse_lazy("inventario:materiales")
    extra_context = {"titulo": "Nuevo material"}
```

- `CreateView` hace el GET, el POST, la validación y el `save()`.
- Usa `form_class`, y no `fields`, para conservar las reglas de `clean_...()`.
- Busca el template `app/modelo_form.html`. Si tu template ya se llama así, no necesitas `template_name`.

### 3. `UpdateView`

**Para tu cuaderno**

```python
class MaterialUpdateView(UpdateView):
    model = Material
    form_class = MaterialForm
    success_url = reverse_lazy("inventario:materiales")
    extra_context = {"titulo": "Editar material"}
```

- `UpdateView` = `CreateView` + `get_object_or_404()` + `instance=`, todo automático.
- La URL debe tener un parámetro llamado exactamente `pk`.

### 4. `reverse_lazy()` y las URLs

**Para tu cuaderno**

```python
from django.urls import reverse_lazy

success_url = reverse_lazy("inventario:materiales")
```

- En atributos de clase se usa `reverse_lazy()`, no `reverse()` ni `redirect()`.

### Si vienes de Laravel

| Laravel | Django |
|---|---|
| `create()` + `store()` en el controlador | `CreateView`: el GET y el POST en una sola clase |
| `edit()` + `update()` | `UpdateView` |
| *Route model binding* con `{material}` | `<int:pk>`: `UpdateView` busca el registro solo |
| `return redirect()->route('materiales.index')` | `success_url = reverse_lazy("inventario:materiales")` |
| Un `FormRequest` con sus reglas | `form_class = MaterialForm` |

### Errores típicos

| Qué hiciste mal | Qué te dice Django |
|---|---|
| Sin `success_url` | Error 500 al guardar: `ImproperlyConfigured: No URL to redirect to. Either provide a url or define a get_absolute_url method on the Model.` Ojo: el registro **sí** se guardó |
| `reverse()` en vez de `reverse_lazy()` | `ImproperlyConfigured: The included URLconf 'config.urls' does not appear to have any patterns in it. ... probably caused by a circular import.` |
| `fields = [...]` en vez de `form_class` | **Sin error**: se pierden las reglas de `clean_...()` |
| Ni `form_class` ni `fields` | `ImproperlyConfigured: Using ModelFormMixin (base class of MaterialCreateView) without the 'fields' attribute is prohibited.` |
| `UpdateView` sin `model` | `ImproperlyConfigured: MaterialUpdateView is missing a QuerySet.` |
| La URL con `<int:id>` en vez de `<int:pk>` | `AttributeError: Generic detail view MaterialUpdateView must be called with either an object pk or a slug in the URLconf.` |

---

## Clase 8: Vistas basadas en clases, parte 3: `DeleteView` y mensajes

### 1. Conceptos

| Concepto | Qué es y para qué sirve |
|---|---|
| **`SuccessMessageMixin`** | Un *mixin*: una clase pequeña que le agrega una función a otra. Este agrega el mensaje de éxito a `CreateView` y `UpdateView`. |
| **`DeleteView`** | La vista de Django para borrar. En GET muestra la confirmación y en POST borra. |
| **Sobrescribir un método** | Escribir en tu clase un método que ya existe en la vista de Django, para agregarle algo. Con `super()` llamas al original, que hace lo normal. |

### 2. Mensajes al crear y editar: `SuccessMessageMixin`

**Para tu cuaderno**

```python
from django.contrib.messages.views import SuccessMessageMixin

class MaterialCreateView(SuccessMessageMixin, CreateView):
    ...
    success_message = "Material %(nombre)s %(color)s creado."
```

- El mixin va a la izquierda. `%(campo)s` toma el dato limpio del formulario.

### 3. `DeleteView`

**Para tu cuaderno**

```python
class MaterialDeleteView(DeleteView):
    model = Material
    template_name = "inventario/material_confirmar_borrar.html"
    success_url = reverse_lazy("inventario:materiales")
    extra_context = {"titulo": "Borrar material"}
```

```html
{% if material.cantidad_pedidos %}
```

- El template por defecto es `app/modelo_confirm_delete.html`.
- En el template, el registro se llama como el modelo (`material`, `pedido`). `UpdateView` también lo pasa así, y `CreateView` no, porque todavía no hay registro. Por eso el título de editar usa `{% if pedido %}: {{ pedido }}{% endif %}`.

### 4. Sobrescribir un método: `form_valid()`

**Para tu cuaderno**

```python
    def form_valid(self, form):
        if self.object.cantidad_pedidos():
            return self.form_invalid(form)
        respuesta = super().form_valid(form)
        messages.success(self.request, f"Material {self.object} borrado.")
        return respuesta
```

- Sobrescribir = escribir tu versión de un método de Django. `super()` hace lo normal: aquí, borrar y redirigir.
- `self.object` es el registro y `self.request` es la petición.
- `form_invalid()` vuelve a mostrar la página sin borrar.
- Al borrar no se usa `SuccessMessageMixin`: el formulario de borrar no tiene campos, y `%(nombre)s` daría `KeyError`.

### 5. Las vistas de función siguen siendo válidas

**Para tu cuaderno**

- Patrón de siempre (listar, crear, editar, borrar) → vista de clase. Lógica particular → vista de función. Las dos son válidas, y el `inicio` de inventario sigue siendo una función.

### Si vienes de Laravel

| Laravel | Django |
|---|---|
| `->with('success', 'Material creado.')` | `success_message = "Material %(nombre)s %(color)s creado."` |
| Traits | Mixins, como `SuccessMessageMixin` |
| `destroy()` en el controlador | `DeleteView` |
| Sobrescribir un método + `parent::metodo()` | `def form_valid(...)` + `super().form_valid(form)` |

### Errores típicos

| Qué hiciste mal | Qué te dice Django |
|---|---|
| El mixin a la derecha: `(CreateView, SuccessMessageMixin)` | **Sin error**: el mensaje no sale |
| Un campo mal escrito: `%(nombr)s` | Error 500: `KeyError: 'nombr'`. Ojo: el registro **sí** se guardó |
| `form_valid()` sin `return` | `ValueError: The view inventario.views.view didn't return an HttpResponse object. It returned None instead.` |
| `form_valid()` sin `super().form_valid(form)` | **Sin error**: no borra nada |
| `form_valid()` sin revisar los pedidos | Error 500: `ProtectedError: ...` |
| `DeleteView` sin `template_name` | `TemplateDoesNotExist: inventario/material_confirm_delete.html` |
| Imports que ya no usas | Ruff: ``F401 [*] `django.shortcuts.get_object_or_404` imported but unused`` |

---

## Prácticas realizadas

| Práctica | Qué hice | Resultado |
|---|---|---|
| 0. `fase3` desde GitHub | Cloné `django-fase2`, apunté `origin` a `django-fase3`, levanté una base nueva (22 migraciones), configuré Ruff con las reglas `DJ` e `I` (reto) e hice el primer push | ✅ |
| 1. Recargar los datos con código | 4 materiales y 4 pedidos con `save()` y `create()`, edición con `save()`, `update()` de los PLA, borrado de Nylon y `ProtectedError` con TPU. Reto: Pepito pasó a PLA Rojo | ✅ |
| 2. Formulario de pedidos | `PedidoForm`, la vista `nuevo_pedido`, su template y su enlace; el pedido de Marta creado desde la web. Reto: enlace Cancelar | ✅ |
| 3. Editar y borrar pedidos | Vistas con `<int:pk>`, `get_object_or_404()`, `instance=` y confirmación por POST; Marta pasó a 7 piezas y se borró Irisas. Reto: título con el pedido | ✅ |
| 4. Validación y mensajes | `UniqueConstraint` en `Material`, `clean_cliente()`, `clean_pieza()` (solo `.stl` o `.3mf`) y mensajes en las vistas. Reto: máximo 50 piezas | ✅ |
| 5. Tests | Solo las correcciones de código, como `delete()` sin asignar. Los tests los escribió Claude | ✅ |
| 6. Listas con `ListView` | `MaterialListView` y `PedidoListView`, con el mismo HTML que las vistas de función | ✅ |
| 7. Crear y editar con vistas de clase | `CreateView` y `UpdateView` con `form_class` y `reverse_lazy()` | ✅ |
| 8. Mensajes, título y borrar | `SuccessMessageMixin`, el título con `{% if pedido %}` y `DeleteView` con `form_valid()`. 63 tests en verde | ✅ |

## Lecciones de las revisiones

- Antes de clonar, sube todo lo pendiente: el clon solo trae lo que está en GitHub.
- En Conventional Commits, el tipo es `docs:`, no `doc:`.
- `update()` sin `filter()` cambia **todos** los registros. Mira siempre el número que devuelve.
- Las prácticas de código se hacen con código: el admin deja su propio historial (`django_admin_log`).
- Los mismos textos en todos los formularios, sin mayúsculas en medio de la frase. Comillas simples en `{% url %}` y una línea en blanco antes del `return`.
- En las URLs de una app no se repite el prefijo que ya pone `include()`. Con `<int:pk>`, un texto da 404; sin `int:`, da error 500. La barra final también cuenta.
- Los enlaces de cada registro van dentro de su `<li>`.
- Un título que depende del registro no puede dejar los dos puntos colgando cuando el registro no existe: `Nuevo pedido: ` salió dos veces. La parte variable, con los dos puntos incluidos, va dentro del `{% if %}`.
- `auto_now_add` pone la fecha solo al crear; editar no la cambia.
- `clean_<campo>()` siempre termina en `return`, y para rechazar lanza `ValidationError`. Sin el `raise`, el error que ves es `Este campo no puede ser nulo.`
- `delete()` devuelve una tupla, así que no se asigna a la variable. El mensaje de éxito va después de la acción.
- El texto que revisa un test tiene que ser idéntico al de la app: un punto, una palabra o una mayúscula de diferencia lo hacen fallar.
- En las vistas de clase, `form_class` conserva las reglas del formulario; con `fields` se pierden sin ningún aviso.
