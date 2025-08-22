"""
Sistema de estilos moderno para Document Scanner Manager
Incluye temas claro y oscuro con estilos CSS/QSS
"""


class ModernStyles:
    """Contiene todos los estilos de la aplicación."""

    # Colores del tema claro
    LIGHT_THEME = {
        'primary': '#0078d4',
        'primary_hover': '#106ebe',
        'primary_pressed': '#005a9e',
        'secondary': '#605e5c',
        'success': '#107c10',
        'warning': '#ff8c00',
        'error': '#d13438',
        'background': '#ffffff',
        'surface': '#faf9f8',
        'surface_alt': '#f3f2f1',
        'border': '#e1dfdd',
        'border_hover': '#c7c6c4',
        'text': '#323130',
        'text_secondary': '#605e5c',
        'text_disabled': '#a19f9d',
        'shadow': 'rgba(0, 0, 0, 0.1)',
        'shadow_strong': 'rgba(0, 0, 0, 0.2)',
    }

    # Colores del tema oscuro
    DARK_THEME = {
        'primary': '#0078d4',
        'primary_hover': '#1890ff',
        'primary_pressed': '#005a9e',
        'secondary': '#8a8886',
        'success': '#00b7c3',
        'warning': '#ffaa44',
        'error': '#ff4757',
        'background': '#1e1e1e',
        'surface': '#2d2d30',
        'surface_alt': '#3e3e42',
        'border': '#484644',
        'border_hover': '#605e5c',
        'text': '#ffffff',
        'text_secondary': '#c8c6c4',
        'text_disabled': '#8a8886',
        'shadow': 'rgba(0, 0, 0, 0.3)',
        'shadow_strong': 'rgba(0, 0, 0, 0.5)',
    }

    @staticmethod
    def get_main_window_style(theme_colors):
        """Estilo para la ventana principal."""
        return f"""
        QMainWindow {{
            background-color: {theme_colors['background']};
            color: {theme_colors['text']};
        }}

        QMainWindow::separator {{
            background-color: {theme_colors['border']};
            width: 1px;
            height: 1px;
        }}
        """

    @staticmethod
    def get_menubar_style(theme_colors):
        """Estilo para la barra de menús."""
        return f"""
        QMenuBar {{
            background-color: {theme_colors['surface']};
            color: {theme_colors['text']};
            border-bottom: 1px solid {theme_colors['border']};
            padding: 4px 8px;
        }}

        QMenuBar::item {{
            background: transparent;
            padding: 6px 12px;
            border-radius: 4px;
            margin: 2px;
        }}

        QMenuBar::item:selected {{
            background-color: {theme_colors['primary']};
            color: white;
        }}

        QMenuBar::item:pressed {{
            background-color: {theme_colors['primary_pressed']};
        }}

        QMenu {{
            background-color: {theme_colors['surface']};
            color: {theme_colors['text']};
            border: 1px solid {theme_colors['border']};
            border-radius: 6px;
            padding: 4px;
        }}

        QMenu::item {{
            padding: 8px 16px;
            border-radius: 4px;
            margin: 1px;
        }}

        QMenu::item:selected {{
            background-color: {theme_colors['primary']};
            color: white;
        }}

        QMenu::separator {{
            height: 1px;
            background-color: {theme_colors['border']};
            margin: 4px 8px;
        }}
        """

    @staticmethod
    def get_toolbar_style(theme_colors):
        """Estilo para la barra de herramientas."""
        return f"""
        QToolBar {{
            background-color: {theme_colors['surface']};
            border: none;
            border-bottom: 1px solid {theme_colors['border']};
            spacing: 4px;
            padding: 8px;
        }}

        QToolBar::separator {{
            background-color: {theme_colors['border']};
            width: 1px;
            margin: 4px 8px;
        }}

        QToolButton {{
            background-color: transparent;
            color: {theme_colors['text']};
            border: 1px solid transparent;
            border-radius: 6px;
            padding: 8px;
            margin: 2px;
            font-weight: 500;
        }}

        QToolButton:hover {{
            background-color: {theme_colors['surface_alt']};
            border-color: {theme_colors['border_hover']};
        }}

        QToolButton:pressed {{
            background-color: {theme_colors['primary']};
            color: white;
        }}

        QToolButton:disabled {{
            color: {theme_colors['text_disabled']};
            background-color: transparent;
        }}
        """

    @staticmethod
    def get_list_widget_style(theme_colors):
        """Estilo para la lista de imágenes."""
        return f"""
        QListWidget {{
            background-color: {theme_colors['surface']};
            color: {theme_colors['text']};
            border: 1px solid {theme_colors['border']};
            border-radius: 8px;
            padding: 8px;
            outline: none;
        }}

        QListWidget::item {{
            background-color: {theme_colors['background']};
            color: {theme_colors['text']};
            border: 1px solid {theme_colors['border']};
            border-radius: 6px;
            padding: 12px;
            margin: 4px;
            min-height: 80px;
        }}

        QListWidget::item:hover {{
            background-color: {theme_colors['surface_alt']};
            border-color: {theme_colors['border_hover']};
            box-shadow: 0 2px 8px {theme_colors['shadow']};
        }}

        QListWidget::item:selected {{
            background-color: {theme_colors['primary']};
            color: white;
            border-color: {theme_colors['primary']};
            box-shadow: 0 4px 12px {theme_colors['shadow_strong']};
        }}

        QListWidget::item:selected:hover {{
            background-color: {theme_colors['primary_hover']};
        }}

        QScrollBar:vertical {{
            background-color: {theme_colors['surface_alt']};
            width: 12px;
            border-radius: 6px;
            margin: 0;
        }}

        QScrollBar::handle:vertical {{
            background-color: {theme_colors['secondary']};
            border-radius: 6px;
            min-height: 20px;
            margin: 2px;
        }}

        QScrollBar::handle:vertical:hover {{
            background-color: {theme_colors['primary']};
        }}

        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        """

    @staticmethod
    def get_preview_label_style(theme_colors):
        """Estilo para el área de previsualización."""
        return f"""
        QLabel#preview {{
            background-color: {theme_colors['surface']};
            border: 2px dashed {theme_colors['border']};
            border-radius: 12px;
            color: {theme_colors['text_secondary']};
            font-size: 16px;
            font-weight: 500;
            padding: 20px;
        }}

        QLabel#preview:hover {{
            border-color: {theme_colors['primary']};
            background-color: {theme_colors['surface_alt']};
        }}
        """

    @staticmethod
    def get_input_style(theme_colors):
        """Estilo para campos de entrada."""
        return f"""
        QLineEdit {{
            background-color: {theme_colors['background']};
            color: {theme_colors['text']};
            border: 2px solid {theme_colors['border']};
            border-radius: 8px;
            padding: 12px 16px;
            font-size: 14px;
            selection-background-color: {theme_colors['primary']};
            selection-color: white;
        }}

        QLineEdit:focus {{
            border-color: {theme_colors['primary']};
            box-shadow: 0 0 0 3px rgba(0, 120, 212, 0.1);
        }}

        QLineEdit:hover {{
            border-color: {theme_colors['border_hover']};
        }}

        QLineEdit:disabled {{
            background-color: {theme_colors['surface_alt']};
            color: {theme_colors['text_disabled']};
            border-color: {theme_colors['border']};
        }}
        """

    @staticmethod
    def get_button_style(theme_colors):
        """Estilo para botones."""
        return f"""
        QPushButton {{
            background-color: {theme_colors['primary']};
            color: white;
            border: none;
            border-radius: 6px;
            padding: 12px 24px;
            font-size: 14px;
            font-weight: 600;
            min-width: 100px;
        }}

        QPushButton:hover {{
            background-color: {theme_colors['primary_hover']};
            box-shadow: 0 2px 8px {theme_colors['shadow']};
        }}

        QPushButton:pressed {{
            background-color: {theme_colors['primary_pressed']};
            box-shadow: 0 1px 3px {theme_colors['shadow']};
        }}

        QPushButton:disabled {{
            background-color: {theme_colors['text_disabled']};
            color: white;
            box-shadow: none;
        }}

        QPushButton.secondary {{
            background-color: {theme_colors['surface_alt']};
            color: {theme_colors['text']};
            border: 1px solid {theme_colors['border']};
        }}

        QPushButton.secondary:hover {{
            background-color: {theme_colors['border_hover']};
            border-color: {theme_colors['secondary']};
        }}

        QPushButton.success {{
            background-color: {theme_colors['success']};
        }}

        QPushButton.success:hover {{
            background-color: {theme_colors['success']};
            filter: brightness(110%);
        }}

        QPushButton.warning {{
            background-color: {theme_colors['warning']};
        }}

        QPushButton.warning:hover {{
            background-color: {theme_colors['warning']};
            filter: brightness(110%);
        }}

        QPushButton.error {{
            background-color: {theme_colors['error']};
        }}

        QPushButton.error:hover {{
            background-color: {theme_colors['error']};
            filter: brightness(110%);
        }}
        """

    @staticmethod
    def get_splitter_style(theme_colors):
        """Estilo para divisores."""
        return f"""
        QSplitter::handle {{
            background-color: {theme_colors['border']};
            border-radius: 2px;
        }}

        QSplitter::handle:horizontal {{
            width: 4px;
            margin: 4px 0;
        }}

        QSplitter::handle:vertical {{
            height: 4px;
            margin: 0 4px;
        }}

        QSplitter::handle:hover {{
            background-color: {theme_colors['primary']};
        }}
        """

    @staticmethod
    def get_statusbar_style(theme_colors):
        """Estilo para la barra de estado."""
        return f"""
        QStatusBar {{
            background-color: {theme_colors['surface']};
            color: {theme_colors['text_secondary']};
            border-top: 1px solid {theme_colors['border']};
            padding: 6px 12px;
            font-size: 13px;
        }}

        QStatusBar::item {{
            border: none;
        }}
        """

    @staticmethod
    def get_label_styles(theme_colors):
        """Estilos para etiquetas."""
        return f"""
        QLabel {{
            color: {theme_colors['text']};
            font-size: 14px;
        }}

        QLabel.heading {{
            color: {theme_colors['text']};
            font-size: 18px;
            font-weight: 600;
            margin: 8px 0;
        }}

        QLabel.subheading {{
            color: {theme_colors['text']};
            font-size: 16px;
            font-weight: 500;
            margin: 6px 0;
        }}

        QLabel.caption {{
            color: {theme_colors['text_secondary']};
            font-size: 12px;
            font-style: italic;
        }}

        QLabel.success {{
            color: {theme_colors['success']};
        }}

        QLabel.warning {{
            color: {theme_colors['warning']};
        }}

        QLabel.error {{
            color: {theme_colors['error']};
        }}
        """

    @staticmethod
    def get_complete_style(theme='light'):
        """Retorna el estilo completo de la aplicación."""
        colors = ModernStyles.LIGHT_THEME if theme == 'light' else ModernStyles.DARK_THEME

        return (
                ModernStyles.get_main_window_style(colors) +
                ModernStyles.get_menubar_style(colors) +
                ModernStyles.get_toolbar_style(colors) +
                ModernStyles.get_list_widget_style(colors) +
                ModernStyles.get_preview_label_style(colors) +
                ModernStyles.get_input_style(colors) +
                ModernStyles.get_button_style(colors) +
                ModernStyles.get_splitter_style(colors) +
                ModernStyles.get_statusbar_style(colors) +
                ModernStyles.get_label_styles(colors)
        )


class StyleManager:
    """Gestiona la aplicación de estilos en la aplicación."""

    def __init__(self, app):
        self.app = app
        self.current_theme = 'light'

    def apply_theme(self, theme='light'):
        """Aplica un tema a toda la aplicación."""
        self.current_theme = theme
        style = ModernStyles.get_complete_style(theme)
        self.app.setStyleSheet(style)

    def toggle_theme(self):
        """Alterna entre tema claro y oscuro."""
        new_theme = 'dark' if self.current_theme == 'light' else 'light'
        self.apply_theme(new_theme)
        return new_theme

    def get_current_theme(self):
        """Retorna el tema actual."""
        return self.current_theme

    @staticmethod
    def get_theme_colors(theme='light'):
        """Obtiene los colores del tema especificado."""
        return ModernStyles.LIGHT_THEME if theme == 'light' else ModernStyles.DARK_THEME