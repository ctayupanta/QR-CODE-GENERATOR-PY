import qrcode  # Importa la biblioteca 'qrcode' para generar códigos QR.

def generar_qr(url, nombre_archivo="codigo_qr.png"):
    """
    Función que genera un código QR a partir de una URL y lo guarda como imagen.
    
    Parámetros:
        url (str): La URL que se convertirá en QR.
        nombre_archivo (str): Nombre del archivo de imagen (por defecto: "codigo_qr.png").
    """
    # 1. Configuración del código QR:
    qr = qrcode.QRCode(
        version=1,  # Versión del QR (1-40). Si es 'None', se ajusta automáticamente.
        error_correction=qrcode.constants.ERROR_CORRECT_L,  # Corrección de errores (L, M, Q, H).
        box_size=10,  # Tamaño de cada "cuadrito" del QR en píxeles.
        border=4,     # Grosor del borde blanco alrededor del QR.
    )
    
    # 2. Añadir la URL al QR:
    qr.add_data(url)  # Introduce la URL en el código QR.
    qr.make(fit=True) # Ajusta automáticamente el tamaño del QR al contenido.

    # 3. Crear la imagen del QR:
    img = qr.make_image(
        fill_color="black",  # Color de los cuadros del QR.
        back_color="white"   # Color de fondo.
    )
    
    # 4. Guardar la imagen:
    img.save(nombre_archivo)  # Guarda el QR como archivo PNG.
    print(f"✅ Código QR generado y guardado como '{nombre_archivo}'.")

# Ejemplo de uso:
if __name__ == "__main__":
    # Pide al usuario la URL y el nombre del archivo:
    url = input("🔗 Ingresa la URL para generar el código QR: ")
    nombre_archivo = input("💾 Nombre del archivo (ej. 'mi_qr.png'): ") or "codigo_qr.png"
    
    # Llama a la función para generar el QR:
    generar_qr(url, nombre_archivo)