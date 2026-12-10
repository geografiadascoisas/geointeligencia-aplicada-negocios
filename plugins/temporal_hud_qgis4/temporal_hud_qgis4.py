from qgis.PyQt.QtCore import Qt, QTimer, QSettings
from qgis.PyQt.QtGui import QAction, QFont, QColor
from qgis.PyQt.QtWidgets import (
    QLabel, QDialog, QVBoxLayout, QFormLayout, QHBoxLayout,
    QComboBox, QLineEdit, QSpinBox, QPushButton, QColorDialog,
    QDialogButtonBox, QSlider
)


class TemporalHudSettingsDialog(QDialog):
    """Small settings dialog for Temporal HUD."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Temporal HUD Settings")
        self.settings = QSettings()
        self.text_color = QColor(self._get("text_color", "#ffffff"))
        self.bg_color = QColor(self._get("bg_color", "#000000"))
        self._build_ui()
        self._load_values()

    def _get(self, key, default):
        return self.settings.value(f"TemporalHud/{key}", default)

    def _set(self, key, value):
        self.settings.setValue(f"TemporalHud/{key}", value)

    def _build_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.date_source = QComboBox()
        self.date_source.addItems(["Auto", "Frame start / range begin", "Frame end / range end"])
        form.addRow("Date source", self.date_source)

        self.preset = QComboBox()
        self.preset.addItems([
            "YYYY/S",
            "Ano: YYYY",
            "YYYY - 1º/2º semestre",
            "Jan-Jun YYYY / Jul-Dez YYYY",
            "Custom"
        ])
        self.preset.currentTextChanged.connect(self._apply_preset)
        form.addRow("Text preset", self.preset)

        self.template = QLineEdit()
        self.template.setPlaceholderText("Example: {year}/{semester}")
        form.addRow("Custom template", self.template)

        self.position = QComboBox()
        self.position.addItems(["Top right", "Top left", "Bottom right", "Bottom left"])
        form.addRow("Position", self.position)

        self.font_size = QSpinBox()
        self.font_size.setRange(8, 120)
        form.addRow("Font size", self.font_size)

        self.margin = QSpinBox()
        self.margin.setRange(0, 300)
        self.margin.setSuffix(" px")
        form.addRow("Margin", self.margin)

        self.padding = QSpinBox()
        self.padding.setRange(0, 100)
        self.padding.setSuffix(" px")
        form.addRow("Padding", self.padding)

        self.opacity = QSlider(Qt.Orientation.Horizontal)
        self.opacity.setRange(0, 255)
        form.addRow("Background opacity", self.opacity)

        color_row = QHBoxLayout()
        self.text_color_btn = QPushButton("Text color")
        self.text_color_btn.clicked.connect(self._choose_text_color)
        self.bg_color_btn = QPushButton("Background color")
        self.bg_color_btn.clicked.connect(self._choose_bg_color)
        color_row.addWidget(self.text_color_btn)
        color_row.addWidget(self.bg_color_btn)

        layout.addLayout(form)
        layout.addLayout(color_row)

        help_label = QLabel(
            "Tokens: {year}, {semester}, {semester_label}, "
            "{semester_range}, {month}, {date}"
        )
        help_label.setWordWrap(True)
        layout.addWidget(help_label)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok |
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def _load_values(self):
        self.date_source.setCurrentText(self._get("date_source", "Auto"))
        self.preset.setCurrentText(self._get("preset", "YYYY/S"))
        self.template.setText(self._get("template", "{year}/{semester}"))
        self.position.setCurrentText(self._get("position", "Top right"))
        self.font_size.setValue(int(self._get("font_size", 28)))
        self.margin.setValue(int(self._get("margin", 20)))
        self.padding.setValue(int(self._get("padding", 10)))
        self.opacity.setValue(int(self._get("opacity", 150)))
        self._update_color_buttons()

    def _apply_preset(self, preset):
        templates = {
            "YYYY/S": "{year}/{semester}",
            "Ano: YYYY": "Ano: {year}",
            "YYYY - 1º/2º semestre": "{year} - {semester_label}",
            "Jan-Jun YYYY / Jul-Dez YYYY": "{semester_range} {year}",
        }
        if preset in templates:
            self.template.setText(templates[preset])

    def _choose_text_color(self):
        color = QColorDialog.getColor(self.text_color, self, "Select text color")
        if color.isValid():
            self.text_color = color
            self._update_color_buttons()

    def _choose_bg_color(self):
        color = QColorDialog.getColor(self.bg_color, self, "Select background color")
        if color.isValid():
            self.bg_color = color
            self._update_color_buttons()

    def _update_color_buttons(self):
        self.text_color_btn.setStyleSheet(f"background-color: {self.text_color.name()};")
        self.bg_color_btn.setStyleSheet(f"background-color: {self.bg_color.name()};")

    def accept(self):
        self._set("date_source", self.date_source.currentText())
        self._set("preset", self.preset.currentText())
        self._set("template", self.template.text() or "{year}/{semester}")
        self._set("position", self.position.currentText())
        self._set("font_size", self.font_size.value())
        self._set("margin", self.margin.value())
        self._set("padding", self.padding.value())
        self._set("opacity", self.opacity.value())
        self._set("text_color", self.text_color.name())
        self._set("bg_color", self.bg_color.name())
        super().accept()


class TemporalHudQgis4:
    def __init__(self, iface):
        self.iface = iface
        self.canvas = iface.mapCanvas()
        self.label = None
        self.action = None
        self.settings_action = None
        self.enabled = False
        self.timer = QTimer()
        self.timer.setInterval(150)
        self.timer.timeout.connect(self.update_hud)
        self.settings = QSettings()

    def initGui(self):
        self.action = QAction("Temporal HUD", self.iface.mainWindow())
        self.action.setCheckable(True)
        self.action.triggered.connect(self.toggle_hud)
        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToMenu("&Temporal HUD", self.action)

        self.settings_action = QAction("Temporal HUD Settings", self.iface.mainWindow())
        self.settings_action.triggered.connect(self.open_settings)
        self.iface.addPluginToMenu("&Temporal HUD", self.settings_action)

    def unload(self):
        if self.action:
            self.iface.removeToolBarIcon(self.action)
            self.iface.removePluginMenu("&Temporal HUD", self.action)
        if self.settings_action:
            self.iface.removePluginMenu("&Temporal HUD", self.settings_action)
        self.disable_hud()

    def toggle_hud(self, checked):
        if checked:
            self.enable_hud()
        else:
            self.disable_hud()

    def enable_hud(self):
        self.enabled = True
        self._create_label()
        self._connect_signals()
        self.timer.start()
        self.update_hud()

    def disable_hud(self):
        self.enabled = False
        self.timer.stop()
        self._disconnect_signals()
        if self.label:
            self.label.hide()
            self.label.deleteLater()
            self.label = None
        if self.action:
            self.action.setChecked(False)

    def open_settings(self):
        dialog = TemporalHudSettingsDialog(self.iface.mainWindow())
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.apply_style()
            self.update_hud()

    def _connect_signals(self):
        try:
            self.canvas.temporalRangeChanged.connect(self.update_hud)
        except Exception:
            pass
        try:
            self.canvas.extentsChanged.connect(self.reposition_label)
        except Exception:
            pass
        try:
            self.canvas.resized.connect(self.reposition_label)
        except Exception:
            pass
        try:
            controller = self.canvas.temporalController()
            controller.updateTemporalRange.connect(self.update_hud)
        except Exception:
            pass

    def _disconnect_signals(self):
        for obj, signal_name in [
            (self.canvas, "temporalRangeChanged"),
            (self.canvas, "extentsChanged"),
            (self.canvas, "resized"),
        ]:
            try:
                getattr(obj, signal_name).disconnect(self.update_hud)
            except Exception:
                pass
            try:
                getattr(obj, signal_name).disconnect(self.reposition_label)
            except Exception:
                pass
        try:
            controller = self.canvas.temporalController()
            controller.updateTemporalRange.disconnect(self.update_hud)
        except Exception:
            pass

    def _get(self, key, default):
        return self.settings.value(f"TemporalHud/{key}", default)

    def _create_label(self):
        if self.label:
            return
        self.label = QLabel(self.canvas)
        self.label.setText("Temporal HUD")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.apply_style()
        self.label.adjustSize()
        self.label.show()
        self.label.raise_()
        self.reposition_label()

    def apply_style(self):
        if not self.label:
            return
        font_size = int(self._get("font_size", 28))
        padding = int(self._get("padding", 10))
        opacity = int(self._get("opacity", 150))
        text_color = QColor(self._get("text_color", "#ffffff"))
        bg_color = QColor(self._get("bg_color", "#000000"))
        font = QFont()
        font.setPointSize(font_size)
        try:
            font.setWeight(QFont.Weight.Bold)
        except Exception:
            font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet(
            "QLabel {"
            f"color: {text_color.name()};"
            f"background-color: rgba({bg_color.red()}, {bg_color.green()}, {bg_color.blue()}, {opacity});"
            f"padding: {padding}px;"
            "border-radius: 6px;"
            "}"
        )

    def update_hud(self):
        if not self.enabled or not self.label:
            return
        text = self._build_temporal_text()
        if self.label.text() != text:
            self.label.setText(text)
            self.label.adjustSize()
            self.reposition_label()
        self.label.raise_()

    def _range_is_usable(self, temporal_range):
        """Return True when the canvas temporal range can provide a valid date."""
        if temporal_range is None:
            return False
        try:
            if temporal_range.isEmpty():
                return False
        except Exception:
            pass
        return True

    def _datetime_is_usable(self, dt):
        """Qt6/QGIS4-safe QDateTime validation."""
        if dt is None:
            return False
        try:
            return dt.isValid()
        except Exception:
            return True

    def _current_datetime(self):
        temporal_range = self.canvas.temporalRange()
        if not self._range_is_usable(temporal_range):
            return None

        source = self._get("date_source", "Auto")

        if source == "Frame start / range begin":
            dt = temporal_range.begin()
        else:
            # Auto and end mode use end - 1 second.
            # This supports cumulative ranges and also works for regular frame ranges.
            try:
                dt = temporal_range.end().addSecs(-1)
            except Exception:
                dt = temporal_range.end()

        if not self._datetime_is_usable(dt):
            # Defensive fallback for unusual ranges.
            try:
                dt = temporal_range.begin()
            except Exception:
                return None

        return dt if self._datetime_is_usable(dt) else None

    def _build_temporal_text(self):
        dt = self._current_datetime()
        if dt is None:
            return "Temporal HUD"

        date = dt.date()
        year = date.year()
        month = date.month()
        semester = 1 if month <= 6 else 2
        semester_label = "1º semestre" if semester == 1 else "2º semestre"
        semester_range = "Jan-Jun" if semester == 1 else "Jul-Dez"

        template = self._get("template", "{year}/{semester}")
        values = {
            "year": str(year),
            "semester": str(semester),
            "semester_label": semester_label,
            "semester_range": semester_range,
            "month": f"{month:02d}",
            "date": date.toString("yyyy-MM-dd"),
        }
        try:
            return template.format(**values)
        except Exception:
            return f"{year}/{semester}"

    def reposition_label(self):
        if not self.label:
            return
        margin = int(self._get("margin", 20))
        position = self._get("position", "Top right")
        canvas_size = self.canvas.size()
        label_size = self.label.sizeHint()

        if position == "Top left":
            x = margin
            y = margin
        elif position == "Bottom right":
            x = canvas_size.width() - label_size.width() - margin
            y = canvas_size.height() - label_size.height() - margin
        elif position == "Bottom left":
            x = margin
            y = canvas_size.height() - label_size.height() - margin
        else:
            x = canvas_size.width() - label_size.width() - margin
            y = margin

        self.label.move(max(0, x), max(0, y))
