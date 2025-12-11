# Módulo de Odoo para Signo del Horóscopo Chino y Sistema de Fidelidad

## Descripción general

Este módulo extiende el modelo estándar res.partner en Odoo para añadir funcionalidades avanzadas relacionadas con información personal y fidelización de clientes.
Incluye:

- Cálculo automático del signo del horóscopo chino según la fecha de nacimiento.

- Cálculo automático de la edad del contacto.

- Campos y reglas para gestionar un sistema básico de membresía (código de socio y nivel de fidelidad).

- Nuevas pestañas y campos en la vista formulario de contactos.

- Inclusión del signo chino y el nivel de fidelidad en las vistas lista y kanban.

- Decoraciones visuales para resaltar niveles de fidelidad Premium/Gold.

Compatible con Odoo 18.

## Funcionalidades
### 1. Fecha de nacimiento y edad

El módulo añade el campo:

- f_nac (Fecha de nacimiento)

Y calcula automáticamente:

- edad (Integer, calculado y almacenado)

La edad se recalcula cada vez que la fecha de nacimiento es modificada.

___

### 2. Signo del horóscopo chino

El módulo incluye una función compute que determina el signo chino a partir del año de nacimiento.
Lista de signos incluida:

`Rata, Buey, Tigre, Conejo, Dragón, Serpiente,
Caballo, Cabra, Mono, Gallo, Perro, Cerdo`


Campo:

- `signo_chino` (Char, calculado y almacenado)

Este campo aparece en formularios, vista lista y vista kanban.

___

### 3. Sistema de fidelidad

Se añaden los siguientes campos:

- `codigo_socio` (Char): Código libre utilizado para clasificar al cliente.

- `nivel_fidelidad` (Char, calculado):

  - Gold → si el código empieza por "G"

  - Premium → si tiene código pero no empieza por G

  - Estándar → si no tiene código

Además, en la vista lista, las filas cuya fidelidad sea Premium o Gold se muestran resaltadas en azul, usando la decoración:

```python
  decoration-info="nivel_fidelidad in ('Premium','Gold')"
```
___

## Modificaciones en vistas

### Vista Formulario (res.partner)

Se añaden dos nuevas pestañas dentro del notebook:

1. Signo Chino

Incluye:

- Fecha de nacimiento

- Edad

- Signo del horóscopo chino

2. Membresía

Incluye:

- Código de socio

- Nivel de fidelidad

___

### Vista Lista (Tree)

Se añade:

- Campo `signo_chino`

- Campo `nivel_fidelidad`

- Decoración azul para filas Premium/Gold

### Vista Kanban

Se añade el campo:

- `signo_chino`

___

## Estructura del módulo

````markdown
partner_chinese_stats/
│
├── __manifest__.py
├── models/
│   └── models.py
└── views/
    └── views.xml
````
___

## Instalación

1. Copiar la carpeta del módulo en:

````bash
  /mnt/extra-addons/partner_chinese_stats
````

2. Reiniciar el servicio de Odoo si está en Docker:

```nginx
    docker compose restart odoo
```


(o el nombre de tu servicio)

3. Activar modo desarrollador en Odoo.

4. Ir a Aplicaciones → Actualizar lista de aplicaciones.

5. Buscar partner_chinese_stats e instalar.

___

## Requisitos

- Odoo 18 (comunitario o enterprise)

- Python 3.9+

- Dependencia: `dateutil`

___

## Capturas

![Captura de pantalla 2025-12-11 201620.png](imagenes/Captura%20de%20pantalla%202025-12-11%20201620.png)

![Captura de pantalla 2025-12-11 201907.png](imagenes/Captura%20de%20pantalla%202025-12-11%20201907.png)

![Captura de pantalla 2025-12-11 201932.png](imagenes/Captura%20de%20pantalla%202025-12-11%20201932.png)

![Captura de pantalla 2025-12-11 202006.png](imagenes/Captura%20de%20pantalla%202025-12-11%20202006.png)
___

## Licencia

Este módulo está distribuido bajo la licencia LGPL-3, compatible con Odoo Community.