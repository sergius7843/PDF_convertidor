"""
Conversión de imágenes a PDF.
"""

from PIL import Image
import os
from typing import List
from core.file_manager import ensure_dir, get_unique_filename

def images_to_individual_pdfs(image_paths: List[str], output_dir: str) -> tuple[bool, str, int]:
    """
    Convierte cada imagen de `image_paths` en un PDF individual y lo guarda en `output_dir`.

    Args:
        image_paths: Lista de rutas de imágenes
        output_dir: Directorio donde guardar los PDFs

    Returns:
        tuple: (éxito, mensaje, cantidad_procesada)
    """
    try:
        ensure_dir(output_dir)
        processed_count = 0

        for image_path in image_paths:
            if not os.path.exists(image_path):
                continue

            try:
                # Obtener nombre base sin extensión
                base_name = os.path.splitext(os.path.basename(image_path))[0]
                pdf_name = f"{base_name}.pdf"
                pdf_path = os.path.join(output_dir, pdf_name)

                # Asegurar nombre único
                pdf_path = get_unique_filename(pdf_path)

                # Convertir imagen a PDF
                with Image.open(image_path) as img:
                    # Convertir a RGB si es necesario (los PDFs no soportan todos los modos)
                    if img.mode != 'RGB':
                        img = img.convert('RGB')

                    img.save(pdf_path, "PDF", resolution=100.0, quality=95)
                    processed_count += 1

            except Exception as e:
                return False, f"Error procesando {os.path.basename(image_path)}: {str(e)}", processed_count

        return True, f"Se crearon {processed_count} PDFs individuales", processed_count

    except Exception as e:
        return False, f"Error general: {str(e)}", 0

def images_to_single_pdf(image_paths: List[str], output_path: str) -> tuple[bool, str]:
    """
    Combina `image_paths` en un único PDF en `output_path`.

    Args:
        image_paths: Lista de rutas de imágenes
        output_path: Ruta completa donde guardar el PDF combinado

    Returns:
        tuple: (éxito, mensaje)
    """
    try:
        if not image_paths:
            return False, "No hay imágenes para procesar"

        # Asegurar que el directorio de salida existe
        output_dir = os.path.dirname(output_path)
        if output_dir:
            ensure_dir(output_dir)

        # Asegurar nombre único
        output_path = get_unique_filename(output_path)

        images = []
        processed_images = []

        # Cargar y procesar todas las imágenes
        for image_path in image_paths:
            if not os.path.exists(image_path):
                continue

            try:
                img = Image.open(image_path)
                # Convertir a RGB si es necesario
                if img.mode != 'RGB':
                    img = img.convert('RGB')

                images.append(img)
                processed_images.append(os.path.basename(image_path))

            except Exception as e:
                # Cerrar imágenes ya abiertas en caso de error
                for opened_img in images:
                    opened_img.close()
                return False, f"Error cargando {os.path.basename(image_path)}: {str(e)}"

        if not images:
            return False, "No se pudieron cargar las imágenes"

        # Guardar todas las imágenes en un PDF
        try:
            first_image = images[0]
            remaining_images = images[1:] if len(images) > 1 else []

            first_image.save(
                output_path,
                "PDF",
                resolution=100.0,
                quality=95,
                save_all=True,
                append_images=remaining_images
            )

            return True, f"PDF combinado creado exitosamente: {os.path.basename(output_path)}"

        finally:
            # Cerrar todas las imágenes
            for img in images:
                img.close()

    except Exception as e:
        return False, f"Error creando PDF combinado: {str(e)}"

def estimate_pdf_size(image_paths: List[str]) -> str:
    """
    Estima el tamaño aproximado del PDF resultante.

    Returns:
        string con estimación del tamaño
    """
    try:
        total_size = 0
        for image_path in image_paths:
            if os.path.exists(image_path):
                total_size += os.path.getsize(image_path)

        # Estimación aproximada (los PDFs suelen ser similares o ligeramente menores)
        estimated_mb = total_size / (1024 * 1024)

        if estimated_mb < 1:
            return f"~{estimated_mb * 1024:.0f} KB"
        else:
            return f"~{estimated_mb:.1f} MB"

    except Exception:
        return "Tamaño desconocido"