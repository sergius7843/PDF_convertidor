import sys
import os
import traceback
from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtCore import Qt
from ui.main_window import MainWindow


def setup_exception_handling():
    """Configura el manejo de excepciones no capturadas."""

    def handle_exception(exc_type, exc_value, exc_traceback):
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_traceback)
            return

        # Crear un mensaje de error más amigable
        error_msg = f"Error inesperado: {exc_type.__name__}: {str(exc_value)}"

        # En modo debug, mostrar el traceback completo
        if os.environ.get('DEBUG', '').lower() in ('1', 'true', 'yes'):
            error_msg += f"\n\nTraceback:\n{''.join(traceback.format_tb(exc_traceback))}"

        try:
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Critical)
            msg_box.setWindowTitle("Error de aplicación")
            msg_box.setText("Se produjo un error inesperado en la aplicación.")
            msg_box.setDetailedText(error_msg)
            msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
            msg_box.exec()
        except:
            # Si no se puede mostrar el diálogo, imprimir en consola
            print(f"Error crítico: {error_msg}", file=sys.stderr)

    sys.excepthook = handle_exception


def main():
    try:
        # Crear aplicación
        app = QApplication(sys.argv)
        app.setApplicationName("Document Scanner Manager")
        app.setApplicationVersion("1.0.0")
        app.setOrganizationName("SergioLabs")
        app.setOrganizationDomain("sergiolabs.dev")

        # Configurar manejo de excepciones
        setup_exception_handling()

        # Configurar estilo y tema
        app.setStyle('Fusion')  # Usar estilo Fusion para mejor apariencia

        # Verificar dependencias críticas
        try:
            from PIL import Image
        except ImportError:
            QMessageBox.critical(
                None,
                "Dependencia faltante",
                "Pillow no está instalado. Ejecuta:\npip install Pillow"
            )
            return 1

        # Crear y mostrar ventana principal
        window = MainWindow()
        window.show()

        # Centrar la ventana en la pantalla
        screen_geometry = app.primaryScreen().geometry()
        window_geometry = window.geometry()
        x = (screen_geometry.width() - window_geometry.width()) // 2
        y = (screen_geometry.height() - window_geometry.height()) // 2
        window.move(x, y)

        return app.exec()

    except Exception as e:
        try:
            QMessageBox.critical(
                None,
                "Error de inicialización",
                f"No se pudo iniciar la aplicación:\n{str(e)}"
            )
        except:
            print(f"Error crítico al iniciar: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())