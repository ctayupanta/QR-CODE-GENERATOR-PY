<h1 align="center">QR CODE GENERATOR | PYTHON</h1>

<p align="center"><strong>Genera códigos QR estáticos en PNG desde cualquier URL</strong></p>

<p align="center">
  <img src="https://img.shields.io/badge/Lenguaje-Python%203-3776AB?style=flat-square" alt="Lenguaje: Python 3">
  <img src="https://img.shields.io/badge/Libreria-qrcode-2E7D32?style=flat-square" alt="Libreria: qrcode">
  <img src="https://img.shields.io/badge/Salida-PNG-6E40C9?style=flat-square" alt="Salida: PNG">
</p>

---

## Sobre el proyecto

Herramienta sencilla escrita en Python que convierte una URL en un código QR y guarda el resultado como una imagen PNG. Funciona localmente y no necesita servicios de generación de códigos QR ni suscripciones.

```mermaid
flowchart LR
    A[URL ingresada] --> B[Generador Python]
    B --> C[Codigo QR PNG]
    C --> D[Escanear con el celular]
```

## Características

- Generación de QR estáticos sin fecha de expiración propia.
- Nombre de archivo personalizable, con `codigo_qr.png` como valor predeterminado.
- Ajuste automático de la versión del QR al contenido.
- Imagen negra sobre fondo blanco y configuración editable.
- Ejecución desde la terminal, sin interfaz gráfica.

## Instalación

Requisitos: Python 3 y pip.

```bash
git clone https://github.com/ctayupanta/QR-CODE-GENERATOR-PY.git
cd QR-CODE-GENERATOR-PY
python -m pip install "qrcode[pil]"
```

En Linux o macOS puedes necesitar `python3` en lugar de `python`. Es recomendable usar un entorno virtual.

## Cómo usarlo

```bash
python generar-qr.py
```

Ejemplo de interacción:

```text
🔗 Ingresa la URL para generar el código QR: https://example.com
💾 Nombre del archivo (ej. 'mi_qr.png'): mi_qr.png
✅ Código QR generado y guardado como 'mi_qr.png'.
```

El archivo PNG se guarda en el directorio de trabajo, salvo que indiques otra ruta. Puedes imprimirlo, incluirlo en documentos o compartirlo digitalmente.

## Personalización

Edita [generar-qr.py](./generar-qr.py) para ajustar estos valores:

| Parámetro | Valor original | Función |
| --- | --- | --- |
| `version` | `1` | Versión inicial; `fit=True` ajusta el tamaño si es necesario |
| `error_correction` | `ERROR_CORRECT_L` | Nivel de corrección de errores |
| `box_size` | `10` | Tamaño en píxeles de cada módulo |
| `border` | `4` | Margen en módulos |
| `fill_color` | `black` | Color de los módulos |
| `back_color` | `white` | Color de fondo |

Mantén suficiente contraste y margen para facilitar la lectura.

## Aplicaciones

Enlaces a sitios web, tarjetas de presentación, redes sociales, documentación, catálogos y material impreso.

> [!NOTE]
> Un QR estático no expira por sí mismo, pero el enlace codificado debe seguir funcionando. Si cambias el destino, tendrás que generar otro código, salvo que hayas utilizado una URL de redirección que controles.

## Autor y contribuciones

Desarrollado por **Christian Tayupanta — El Inge Tayu**.

- [Perfil de GitHub](https://github.com/ctayupanta)
- [Reportar un problema o proponer mejoras](https://github.com/ctayupanta/QR-CODE-GENERATOR-PY/issues)

## Licencia

El repositorio no incluye un archivo de licencia explícito. Consulta al autor antes de redistribuir o reutilizar el material.

<p align="center">Si este proyecto te resulta útil, considera dejar una ⭐ en el repositorio.</p>
