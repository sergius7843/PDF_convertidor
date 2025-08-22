"""
Utilidades de manejo de archivos: sanitización de nombres, rutas, etc.
"""

import os
import re
from typing import List
from pathlib import Path

def sanitize_filename(name: str) -> str:
    """
    Devuelve un nombre de archivo seguro (sin caracteres ilegales).
    """
    if not name or not name.strip():
        return "archivo"

    name = name.strip()
    # Remover caracteres ilegales en Windows/Linux
    illegal_chars = r'[<>:"/\\|?*]'
    name = re.sub(illegal_chars, "_", name)

    # Remover caracteres de control
    name = re.sub(r'[\x00-\x1f\x7f-\x9f]', "_", name)

    # Evitar nombres reservados en Windows
    reserved_names = {
        'CON', 'PRN', 'AUX', 'NUL',
        'COM1', 'COM2', 'COM3', 'COM4', 'COM5', 'COM6', 'COM7', 'COM8', 'COM9',
        'LPT1', 'LPT2', 'LPT3', 'LPT4', 'LPT5', 'LPT6', 'LPT7', 'LPT8', 'LPT9'
    }

    base_name = os.path.splitext(name)[0].upper()
    if base_name in reserved_names:
        name = f"_{name}"

    # Limitar longitud (255 caracteres es el límite en la mayoría de sistemas)
    if len(name) > 255:
        base, ext = os.path.splitext(name)
        name = base[:255-len(ext)] + ext

    return name

def ensure_dir(path: str) -> None:
    """
    Crea el directorio si no existe.
    """
    os.makedirs(path, exist_ok=True)

def get_supported_image_extensions() -> List[str]:
    """
    Retorna las extensiones de imagen soportadas.
    """
    return ['.png', '.jpg', '.jpeg', '.bmp', '.tif', '.tiff', '.gif']

def is_image_file(file_path: str) -> bool:
    """
    Verifica si un archivo es una imagen soportada.
    """
    ext = Path(file_path).suffix.lower()
    return ext in get_supported_image_extensions()

def get_unique_filename(file_path: str) -> str:
    """
    Si el archivo existe, genera un nombre único añadiendo un número.
    """
    if not os.path.exists(file_path):
        return file_path

    directory = os.path.dirname(file_path)
    name, ext = os.path.splitext(os.path.basename(file_path))

    counter = 1
    while True:
        new_name = f"{name} ({counter}){ext}"
        new_path = os.path.join(directory, new_name)
        if not os.path.exists(new_path):
            return new_path
        counter += 1

def rename_file_safely(old_path: str, new_name: str) -> tuple[bool, str]:
    """
    Renombra un archivo de forma segura.
    Retorna (éxito, mensaje/nueva_ruta).
    """
    try:
        if not os.path.exists(old_path):
            return False, "El archivo original no existe"

        directory = os.path.dirname(old_path)
        old_ext = os.path.splitext(old_path)[1]

        # Sanitizar el nuevo nombre
        new_name = sanitize_filename(new_name)

        # Asegurar que tiene la extensión correcta
        if not new_name.lower().endswith(old_ext.lower()):
            new_name += old_ext

        new_path = os.path.join(directory, new_name)

        # Verificar que no estamos sobrescribiendo un archivo existente
        if os.path.exists(new_path) and os.path.abspath(old_path) != os.path.abspath(new_path):
            return False, f"Ya existe un archivo llamado: {new_name}"

        # Si es el mismo archivo, no hacer nada
        if os.path.abspath(old_path) == os.path.abspath(new_path):
            return True, new_path

        os.rename(old_path, new_path)
        return True, new_path

    except PermissionError:
        return False, "Sin permisos para renombrar el archivo"
    except OSError as e:
        return False, f"Error del sistema: {str(e)}"
    except Exception as e:
        return False, f"Error inesperado: {str(e)}"