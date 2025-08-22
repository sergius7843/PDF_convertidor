from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout

class ImageItemWidget(QWidget):
    """
    Esqueleto de un widget de item:
    [Miniatura]  [Nombre editable ...................]  [⟲ Rot Izq] [⟳ Rot Der]
    """
    def __init__(self, parent=None):
        super().__init__(parent)

        self.lbl_thumb = QLabel("Miniatura")
        self.lbl_thumb.setFixedSize(120, 80)
        self.lbl_thumb.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_thumb.setStyleSheet("QLabel { background: #333; color: #aaa; border: 1px solid #444; }")

        self.txt_name = QLineEdit()
        self.txt_name.setPlaceholderText("nombre_de_archivo")

        self.btn_rot_left = QPushButton("⟲")
        self.btn_rot_right = QPushButton("⟳")

        left = QVBoxLayout()
        left.addWidget(self.lbl_thumb)

        right = QHBoxLayout()
        right.addWidget(self.txt_name, 1)
        right.addWidget(self.btn_rot_left)
        right.addWidget(self.btn_rot_right)

        root = QHBoxLayout(self)
        root.setContentsMargins(6, 6, 6, 6)
        root.setSpacing(8)
        root.addLayout(left)
        root.addLayout(right)

    # Métodos públicos que rellenaremos luego
    def set_thumbnail(self, qpixmap):
        self.lbl_thumb.setPixmap(qpixmap)

    def set_filename(self, name: str):
        self.txt_name.setText(name)

    def filename(self) -> str:
        return self.txt_name.text().strip()
