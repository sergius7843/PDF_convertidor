import os
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QAction, QPixmap, QIcon, QDragEnterEvent, QDropEvent
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QSplitter, QListWidget, QLabel, QVBoxLayout,
    QHBoxLayout, QLineEdit, QStatusBar, QToolBar, QMessageBox,
    QFileDialog, QListWidgetItem
)

from core.file_manager import sanitize_filename, rename_file_safely, is_image_file
from core.image_processor import rotate_image_left, rotate_image_right, create_thumbnail
from core.pdf_converter import images_to_individual_pdfs, images_to_single_pdf


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Document Scanner Manager")
        self.resize(1200, 700)

        self.image_paths = []  # Lista de rutas de imágenes
        self.current_index = -1  # Índice de la imagen seleccionada actualmente

        self._create_actions()
        self._create_menus()
        self._create_toolbar()
        self._create_central()
        self._create_statusbar()

        self.setAcceptDrops(True)
        self.update_ui_state()

    def _create_statusbar(self):
        sb = QStatusBar()
        self.setStatusBar(sb)
        sb.showMessage("Listo. Carga imágenes para comenzar.")

    def update_ui_state(self):
        """Actualiza el estado de los elementos de UI según si hay imágenes cargadas."""
        has_images = len(self.image_paths) > 0
        has_selection = self.current_index >= 0

        # Habilitar/deshabilitar acciones
        self.act_export_individual.setEnabled(has_images)
        self.act_export_combined.setEnabled(has_images)
        self.act_rotate_left.setEnabled(has_selection)
        self.act_rotate_right.setEnabled(has_selection)
        self.act_delete_selected.setEnabled(has_selection)

    # --- Acciones para funcionalidades no implementadas ---
    def _not_implemented(self):
        """Muestra un mensaje para funcionalidades pendientes."""
        QMessageBox.information(
            self,
            "Función en desarrollo",
            "Esta funcionalidad estará disponible próximamente."
        )

    # --- Exportación PDFs ---
    def _export_individual_pdfs(self):
        if not self.image_paths:
            QMessageBox.warning(self, "Sin imágenes", "No hay imágenes cargadas.")
            return

        folder = QFileDialog.getExistingDirectory(self, "Selecciona carpeta de destino")
        if not folder:
            return

        success, message, count = images_to_individual_pdfs(self.image_paths, folder)

        if success:
            QMessageBox.information(self, "Éxito", message)
        else:
            QMessageBox.critical(self, "Error", message)

    def _export_combined_pdf(self):
        if not self.image_paths:
            QMessageBox.warning(self, "Sin imágenes", "No hay imágenes cargadas.")
            return

        save_path, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar PDF combinado",
            "documento_combinado.pdf",
            "PDF (*.pdf)"
        )
        if not save_path:
            return

        success, message = images_to_single_pdf(self.image_paths, save_path)

        if success:
            QMessageBox.information(self, "Éxito", message)
        else:
            QMessageBox.critical(self, "Error", message)

    # --- UI factory methods ---
    def _create_actions(self):
        # Archivo
        self.act_open_images = QAction("Abrir imágenes…", self)
        self.act_export_individual = QAction("Exportar PDFs individuales…", self)
        self.act_export_combined = QAction("Exportar PDF combinado…", self)
        self.act_exit = QAction("Salir", self)

        # Edición
        self.act_rotate_left = QAction("Rotar 90° Izq", self)
        self.act_rotate_right = QAction("Rotar 90° Der", self)
        self.act_delete_selected = QAction("Eliminar seleccionados", self)

        # Ver / Ayuda
        self.act_toggle_preview = QAction("Mostrar/Ocultar previsualización", self)
        self.act_toggle_preview.setCheckable(True)
        self.act_toggle_preview.setChecked(True)
        self.act_about = QAction("Acerca de…", self)

        # Conectar acciones implementadas
        self.act_open_images.triggered.connect(self.open_images)
        self.act_exit.triggered.connect(self.close)
        self.act_rotate_left.triggered.connect(lambda: self._rotate_selected("left"))
        self.act_rotate_right.triggered.connect(lambda: self._rotate_selected("right"))
        self.act_export_individual.triggered.connect(self._export_individual_pdfs)
        self.act_export_combined.triggered.connect(self._export_combined_pdf)

        # Conectar acciones no implementadas
        self.act_delete_selected.triggered.connect(self._not_implemented)
        self.act_toggle_preview.triggered.connect(self._not_implemented)
        self.act_about.triggered.connect(self._not_implemented)

    def _create_menus(self):
        menubar = self.menuBar()

        m_file = menubar.addMenu("Archivo")
        m_file.addAction(self.act_open_images)
        m_file.addSeparator()
        m_file.addAction(self.act_export_individual)
        m_file.addAction(self.act_export_combined)
        m_file.addSeparator()
        m_file.addAction(self.act_exit)

        m_edit = menubar.addMenu("Edición")
        m_edit.addAction(self.act_rotate_left)
        m_edit.addAction(self.act_rotate_right)
        m_edit.addSeparator()
        m_edit.addAction(self.act_delete_selected)

        m_view = menubar.addMenu("Ver")
        m_view.addAction(self.act_toggle_preview)

        m_help = menubar.addMenu("Ayuda")
        m_help.addAction(self.act_about)

    def _create_toolbar(self):
        tb = QToolBar("Acciones")
        tb.setIconSize(QSize(20, 20))
        self.addToolBar(tb)

        tb.addAction(self.act_open_images)
        tb.addSeparator()
        tb.addAction(self.act_export_individual)
        tb.addAction(self.act_export_combined)
        tb.addSeparator()
        tb.addAction(self.act_rotate_left)
        tb.addAction(self.act_rotate_right)

    def _create_central(self):
        # Splitter principal: lista izquierda, preview derecha
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Panel izquierdo: lista de imágenes
        self.list_images = QListWidget()
        self.list_images.setSelectionMode(QListWidget.SelectionMode.SingleSelection)
        self.list_images.itemSelectionChanged.connect(self._on_item_selected)
        self.list_images.setMinimumWidth(300)
        splitter.addWidget(self.list_images)

        # Panel derecho: previsualización + campo nombre
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(8, 8, 8, 8)
        right_layout.setSpacing(8)

        self.lbl_preview = QLabel("Previsualización\n\nCarga imágenes para comenzar")
        self.lbl_preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_preview.setMinimumSize(400, 400)
        self.lbl_preview.setStyleSheet(
            "QLabel { background: #f5f5f5; color: #666; border: 2px dashed #ccc; "
            "border-radius: 8px; font-size: 14px; }"
        )
        self.lbl_preview.setScaledContents(False)
        right_layout.addWidget(self.lbl_preview, 1)

        # Área de renombrado
        rename_layout = QVBoxLayout()

        rename_label = QLabel("Nombre del archivo:")
        rename_label.setStyleSheet("font-weight: bold;")
        rename_layout.addWidget(rename_label)

        self.txt_filename = QLineEdit()
        self.txt_filename.setPlaceholderText("Selecciona una imagen para renombrar...")
        self.txt_filename.setEnabled(False)
        self.txt_filename.returnPressed.connect(self._rename_current)
        self.txt_filename.setStyleSheet(
            "QLineEdit { padding: 8px; font-size: 13px; border: 2px solid #ddd; "
            "border-radius: 4px; } "
            "QLineEdit:focus { border-color: #0078d4; }"
        )
        rename_layout.addWidget(self.txt_filename)

        # Instrucciones
        instructions = QLabel("💡 Presiona Enter para renombrar y Tab para ir al siguiente")
        instructions.setStyleSheet("color: #666; font-size: 11px; font-style: italic;")
        instructions.setWordWrap(True)
        rename_layout.addWidget(instructions)

        right_layout.addLayout(rename_layout)

        # Configurar splitter
        splitter.addWidget(right_panel)
        splitter.setStretchFactor(0, 1)  # Lista: 1 parte
        splitter.setStretchFactor(1, 2)  # Preview: 2 partes

        self.setCentralWidget(splitter)

    # --- Drag and Drop ---
    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.accept()
        else:
            event.ignore()

    def dropEvent(self, event: QDropEvent):
        files = []
        for url in event.mimeData().urls():
            if url.isLocalFile():
                file_path = url.toLocalFile()
                if is_image_file(file_path):
                    files.append(file_path)

        if files:
            self.add_images(files)
        else:
            QMessageBox.warning(
                self, "Archivos no válidos",
                "Por favor arrastra solo archivos de imagen válidos."
            )

    # --- Funcionalidades principales ---
    def open_images(self):
        paths, _ = QFileDialog.getOpenFileNames(
            self,
            "Selecciona imágenes",
            "",
            "Imágenes (*.png *.jpg *.jpeg *.bmp *.tif *.tiff *.gif)"
        )
        if paths:
            self.add_images(paths)

    def add_images(self, paths):
        added_count = 0
        for path in paths:
            if not os.path.isfile(path):
                continue
            if path in self.image_paths:
                continue  # evitar duplicados

            if not is_image_file(path):
                continue

            self.image_paths.append(path)
            item = self._create_list_item(path)
            self.list_images.addItem(item)
            added_count += 1

        if added_count > 0:
            self.statusBar().showMessage(f"{added_count} imágenes cargadas.", 3000)
            self.update_ui_state()

            # Si no hay selección, seleccionar la primera
            if self.current_index == -1 and self.image_paths:
                self.list_images.setCurrentRow(0)

    def _create_list_item(self, image_path: str) -> QListWidgetItem:
        """Crea un item de lista para una imagen."""
        item = QListWidgetItem(os.path.basename(image_path))
        item.setData(Qt.ItemDataRole.UserRole, image_path)

        # Crear miniatura
        thumbnail = create_thumbnail(image_path, (120, 80))
        if thumbnail:
            # Convertir PIL Image a QPixmap
            thumbnail_rgb = thumbnail.convert('RGB')
            qimg = thumbnail_rgb.toqimage() if hasattr(thumbnail_rgb, 'toqimage') else None

            if qimg is None:
                # Fallback: convertir manualmente
                import io
                buffer = io.BytesIO()
                thumbnail_rgb.save(buffer, format='PNG')
                qimg = QPixmap()
                qimg.loadFromData(buffer.getvalue())
            else:
                qimg = QPixmap.fromImage(qimg)

            item.setIcon(QIcon(qimg))

        return item

    def _on_item_selected(self):
        """Maneja la selección de un elemento en la lista."""
        items = self.list_images.selectedItems()
        if not items:
            self.current_index = -1
            self.lbl_preview.clear()
            self.lbl_preview.setText("Selecciona una imagen para previsualizar")
            self.txt_filename.setText("")
            self.txt_filename.setPlaceholderText("Selecciona una imagen para renombrar...")
            self.txt_filename.setEnabled(False)
            self.update_ui_state()
            return

        item = items[0]
        path = item.data(Qt.ItemDataRole.UserRole)

        try:
            self.current_index = self.image_paths.index(path)
        except ValueError:
            # La imagen no está en la lista (error interno)
            self.current_index = -1
            self.update_ui_state()
            return

        # Mostrar previsualización
        self._update_preview(path)

        # Actualizar campo de nombre
        filename = os.path.basename(path)
        self.txt_filename.setText(filename)
        self.txt_filename.setEnabled(True)
        self.txt_filename.setPlaceholderText("Escribe el nuevo nombre...")

        # Seleccionar solo la parte sin extensión para facilitar el renombrado
        base_name = os.path.splitext(filename)[0]
        self.txt_filename.setFocus()
        self.txt_filename.setSelection(0, len(base_name))

        self.update_ui_state()

    def _update_preview(self, image_path: str):
        """Actualiza la previsualización de la imagen."""
        try:
            pixmap = QPixmap(image_path)
            if pixmap.isNull():
                self.lbl_preview.setText("Error: No se pudo cargar la imagen")
                return

            # Escalar la imagen manteniendo la proporción
            label_size = self.lbl_preview.size()
            scaled_pixmap = pixmap.scaled(
                label_size.width() - 20,  # Margen
                label_size.height() - 20,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            self.lbl_preview.setPixmap(scaled_pixmap)

        except Exception as e:
            self.lbl_preview.setText(f"Error al cargar imagen:\n{str(e)}")

    # --- Renombrado de archivos ---
    def _rename_current(self):
        """Renombra el archivo actualmente seleccionado."""
        if self.current_index == -1 or self.current_index >= len(self.image_paths):
            return

        new_name = self.txt_filename.text().strip()
        if not new_name:
            QMessageBox.warning(self, "Nombre vacío", "El nombre del archivo no puede estar vacío.")
            return

        old_path = self.image_paths[self.current_index]

        # Sanitizar el nombre
        new_name = sanitize_filename(new_name)

        # Renombrar usando la función segura
        success, result = rename_file_safely(old_path, new_name)

        if success:
            # Actualizar datos internos
            self.image_paths[self.current_index] = result

            # Actualizar el item de la lista
            current_row = self.list_images.currentRow()
            if current_row >= 0:
                item = self.list_images.item(current_row)
                item.setText(os.path.basename(result))
                item.setData(Qt.ItemDataRole.UserRole, result)

            self.statusBar().showMessage(f"Archivo renombrado a {os.path.basename(result)}", 3000)

            # Mover al siguiente archivo automáticamente
            self._move_to_next_item()

        else:
            QMessageBox.warning(self, "Error al renombrar", result)

    def _move_to_next_item(self):
        """Mueve la selección al siguiente archivo."""
        if self.current_index + 1 < len(self.image_paths):
            next_row = self.current_index + 1
            self.list_images.setCurrentRow(next_row)
        else:
            # Si estamos en el último archivo, mostrar mensaje
            self.statusBar().showMessage("Has llegado al último archivo.", 3000)

    def _move_to_previous_item(self):
        """Mueve la selección al archivo anterior."""
        if self.current_index > 0:
            prev_row = self.current_index - 1
            self.list_images.setCurrentRow(prev_row)

    # --- Manejo de teclas ---
    def keyPressEvent(self, event):
        """Maneja las teclas presionadas."""
        if event.key() == Qt.Key.Key_Tab:
            # Tab: renombrar y mover al siguiente
            if self.txt_filename.isEnabled() and self.txt_filename.hasFocus():
                self._rename_current()
                event.accept()
                return
        elif event.key() == Qt.Key.Key_Up:
            # Flecha arriba: ir al archivo anterior
            if self.txt_filename.hasFocus():
                self._move_to_previous_item()
                event.accept()
                return
        elif event.key() == Qt.Key.Key_Down:
            # Flecha abajo: ir al siguiente archivo
            if self.txt_filename.hasFocus():
                self._move_to_next_item()
                event.accept()
                return
        elif event.key() == Qt.Key.Key_Escape:
            # Escape: cancelar renombrado (restaurar nombre original)
            if self.txt_filename.isEnabled():
                if self.current_index >= 0:
                    original_name = os.path.basename(self.image_paths[self.current_index])
                    self.txt_filename.setText(original_name)
                event.accept()
                return

        super().keyPressEvent(event)

    # --- Rotación de imágenes ---
    def _rotate_selected(self, direction: str):
        """Rota la imagen seleccionada."""
        if self.current_index == -1:
            QMessageBox.warning(self, "Sin selección", "Selecciona una imagen para rotar.")
            return

        current_path = self.image_paths[self.current_index]

        # Rotar la imagen
        if direction == "left":
            success, message = rotate_image_left(current_path)
        else:
            success, message = rotate_image_right(current_path)

        if not success:
            QMessageBox.critical(self, "Error de rotación", message)
            return

        # Actualizar miniatura en la lista
        current_row = self.list_images.currentRow()
        if current_row >= 0:
            item = self.list_images.item(current_row)
            # Recrear la miniatura
            thumbnail = create_thumbnail(current_path, (120, 80))
            if thumbnail:
                thumbnail_rgb = thumbnail.convert('RGB')
                qimg = thumbnail_rgb.toqimage() if hasattr(thumbnail_rgb, 'toqimage') else None

                if qimg is None:
                    import io
                    buffer = io.BytesIO()
                    thumbnail_rgb.save(buffer, format='PNG')
                    qimg = QPixmap()
                    qimg.loadFromData(buffer.getvalue())
                else:
                    qimg = QPixmap.fromImage(qimg)

                item.setIcon(QIcon(qimg))

        # Actualizar previsualización
        self._update_preview(current_path)

        self.statusBar().showMessage(f"Imagen rotada hacia la {'izquierda' if direction == 'left' else 'derecha'}",
                                     2000)

    # --- Manejo del redimensionado ---
    def resizeEvent(self, event):
        """Actualiza la previsualización cuando se redimensiona la ventana."""
        super().resizeEvent(event)
        if self.current_index >= 0:
            current_path = self.image_paths[self.current_index]
            self._update_preview(current_path)

    def closeEvent(self, event):
        """Maneja el cierre de la aplicación."""
        if self.image_paths:
            reply = QMessageBox.question(
                self,
                "Confirmar salida",
                f"Tienes {len(self.image_paths)} imágenes cargadas.\n¿Estás seguro de que quieres salir?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.No:
                event.ignore()
                return

        event.accept()