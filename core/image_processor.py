"""
Procesamiento de imágenes: rotación, filtro de escaneo, recorte automático.
"""

from PIL import Image
import os
from typing import Optional

def rotate_image(image_path: str, degrees: int) -> tuple[bool, str]:
    """
    Rota la imagen in-place por los grados especificados.

    Args:
        image_path: Ruta de la imagen
        degrees: Grados de rotación (90, -90, 180, etc.)

    Returns:
        tuple: (éxito, mensaje de error si falla)
    """
    try:
        if not os.path.exists(image_path):
            return False, "El archivo no existe"

        with Image.open(image_path) as img:
            # Rotar la imagen
            rotated = img.rotate(-degrees, expand=True)  # PIL rota en sentido contrario

            # Preservar el formato original
            original_format = img.format or 'JPEG'

            # Guardar la imagen rotada
            if original_format.upper() == 'JPEG':
                rotated = rotated.convert('RGB')

            rotated.save(image_path, format=original_format, quality=95)

        return True, ""

    except Exception as e:
        return False, f"Error al rotar la imagen: {str(e)}"

def rotate_image_left(image_path: str) -> tuple[bool, str]:
    """Rota la imagen 90 grados a la izquierda."""
    return rotate_image(image_path, 90)

def rotate_image_right(image_path: str) -> tuple[bool, str]:
    """Rota la imagen 90 grados a la derecha."""
    return rotate_image(image_path, -90)

def get_image_info(image_path: str) -> Optional[dict]:
    """
    Obtiene información básica de una imagen.

    Returns:
        dict con 'width', 'height', 'format', 'mode' o None si hay error
    """
    try:
        with Image.open(image_path) as img:
            return {
                'width': img.width,
                'height': img.height,
                'format': img.format,
                'mode': img.mode
            }
    except Exception:
        return None

def create_thumbnail(image_path: str, size: tuple[int, int] = (120, 120)) -> Optional[Image.Image]:
    """
    Crea una miniatura de la imagen.

    Args:
        image_path: Ruta de la imagen
        size: Tamaño máximo de la miniatura (width, height)

    Returns:
        Image object o None si hay error
    """
    try:
        with Image.open(image_path) as img:
            # Crear una copia para la miniatura
            thumbnail = img.copy()
            thumbnail.thumbnail(size, Image.Resampling.LANCZOS)
            return thumbnail
    except Exception:
        return None

def apply_scanner_filter(image_path: str) -> tuple[bool, str]:
    """
    Aplica un filtro tipo 'scanner' para mejorar contraste/lectura.
    TODO: implementar con OpenCV / Pillow.
    """
    # Por ahora, implementación básica
    try:
        with Image.open(image_path) as img:
            # Convertir a escala de grises si es necesario
            if img.mode != 'L':
                img = img.convert('L')

            # Ajustar contraste básico (esto se puede mejorar)
            # TODO: Implementar filtros más avanzados

            img.save(image_path, quality=95)

        return True, ""
    except Exception as e:
        return False, f"Error al aplicar filtro: {str(e)}"

def auto_crop(image_path: str) -> tuple[bool, str]:
    """
    Detecta bordes y recorta automáticamente.
    TODO: implementar con OpenCV (detección de contornos + warp perspective).
    """
    # Placeholder para futura implementación
    return False, "Función no implementada aún"