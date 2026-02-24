"""
Dialog for adding a new radio station.
"""
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QMessageBox, QWidget
)
from PyQt6.QtCore import Qt
from ..models import RadioStation
from ..validator import StreamValidator


class AddStationDialog(QDialog):
    """Dialog for adding a new radio station."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Radio Station")
        self.setModal(True)
        self.setMinimumWidth(400)
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the dialog UI."""
        layout = QVBoxLayout(self)
        layout.setSpacing(16)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # URL Input
        url_label = QLabel("Stream URL (HTTPS required):")
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("https://example.com/stream")
        self.url_input.textChanged.connect(self.validate_input)
        
        # Title Input
        title_label = QLabel("Title (optional):")
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Leave empty to auto-extract from URL")
        self.title_input.textChanged.connect(self.validate_input)
        
        # Preview label
        self.preview_label = QLabel("")
        self.preview_label.setObjectName("statusLabel")
        self.preview_label.setWordWrap(True)
        
        # Error label
        self.error_label = QLabel("")
        self.error_label.setObjectName("errorLabel")
        self.error_label.setWordWrap(True)
        self.error_label.hide()
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.reject)
        
        self.add_button = QPushButton("Add Station")
        self.add_button.setObjectName("primaryButton")
        self.add_button.setEnabled(False)
        self.add_button.clicked.connect(self.accept)
        
        button_layout.addWidget(self.cancel_button)
        button_layout.addWidget(self.add_button)
        
        # Add to layout
        layout.addWidget(url_label)
        layout.addWidget(self.url_input)
        layout.addWidget(title_label)
        layout.addWidget(self.title_input)
        layout.addWidget(self.preview_label)
        layout.addWidget(self.error_label)
        layout.addLayout(button_layout)
    
    def validate_input(self):
        """Validate input and update UI."""
        url = self.url_input.text().strip()
        title = self.title_input.text().strip()
        
        self.error_label.hide()
        
        if not url:
            self.preview_label.setText("")
            self.add_button.setEnabled(False)
            return
        
        # Validate URL format
        is_valid, error = StreamValidator.validate_url_format(url)
        if not is_valid:
            self.error_label.setText(error)
            self.error_label.show()
            self.add_button.setEnabled(False)
            self.preview_label.setText("")
            return
        
        # Show preview title
        effective_title = title if title else RadioStation.extract_title_from_url(url)
        self.preview_label.setText(f"Preview: {effective_title}")
        self.add_button.setEnabled(True)
    
    def get_station_data(self) -> RadioStation:
        """Get the created station."""
        url = self.url_input.text().strip()
        title = self.title_input.text().strip()

        if not title:
            title = RadioStation.extract_title_from_url(url)

        return RadioStation(id=None, url=url, title=title)

    @staticmethod
    def get_station(parent=None) -> tuple[RadioStation | None, bool]:
        """Static method to show dialog and get station."""
        dialog = AddStationDialog(parent)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            return dialog.get_station_data(), True
        return None, False
