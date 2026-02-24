"""
Main player window widget.
"""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QSlider, QFrame
)
from PyQt6.QtCore import Qt, QTimer
from ..player_service import PlayerService


class PlayerWidget(QWidget):
    """Main player widget with controls."""
    
    def __init__(self, player_service: PlayerService, parent=None):
        super().__init__(parent)
        self.player_service = player_service
        self.current_title = "No station selected"
        self.setup_ui()
        self.connect_signals()
    
    def setup_ui(self):
        """Set up the player UI."""
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Station Title
        self.title_label = QLabel(self.current_title)
        self.title_label.setObjectName("titleLabel")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setWordWrap(True)
        
        # Status Label
        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("statusLabel")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Visualizer bar (decorative)
        self.visualizer = QFrame()
        self.visualizer.setFixedHeight(4)
        self.visualizer.setStyleSheet("background-color: #282828; border-radius: 2px;")
        
        # Spacer
        layout.addStretch()
        
        # Title and Status
        layout.addWidget(self.title_label)
        layout.addWidget(self.status_label)
        
        # Spacer
        layout.addStretch()
        
        # Visualizer
        layout.addWidget(self.visualizer)
        
        # Spacer
        layout.addStretch()
        
        # Play/Pause Button
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.play_pause_button = QPushButton("▶")
        self.play_pause_button.setObjectName("playPauseButton")
        self.play_pause_button.clicked.connect(self.toggle_play_pause)
        self.play_pause_button.setEnabled(False)
        
        button_layout.addWidget(self.play_pause_button)
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        # Spacer
        layout.addStretch()
        
        # Volume Control
        volume_layout = QHBoxLayout()
        volume_layout.setSpacing(10)
        
        volume_icon = QLabel("🔊")
        volume_icon.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        
        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setMinimum(0)
        self.volume_slider.setMaximum(100)
        self.volume_slider.setValue(self.player_service.get_volume())
        self.volume_slider.setFixedWidth(200)
        
        self.volume_label = QLabel(f"{self.player_service.get_volume()}%")
        self.volume_label.setFixedWidth(40)
        self.volume_label.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        
        volume_layout.addWidget(volume_icon)
        volume_layout.addWidget(self.volume_slider)
        volume_layout.addWidget(self.volume_label)
        
        layout.addLayout(volume_layout)
        
        # Spacer
        layout.addStretch()
        
        # Connect volume slider
        self.volume_slider.valueChanged.connect(self.on_volume_changed)
    
    def connect_signals(self):
        """Connect player service signals."""
        self.player_service.state_changed.connect(self.on_state_changed)
        self.player_service.error_occurred.connect(self.on_error)
        self.player_service.volume_changed.connect(self.on_volume_service_changed)
    
    def set_station(self, title: str):
        """Set the current station title."""
        self.current_title = title
        self.title_label.setText(title)
        self.play_pause_button.setEnabled(True)
        self.status_label.setText("Playing")
    
    def reset_station(self):
        """Reset player widget state."""
        self.current_title = "No station selected"
        self.title_label.setText(self.current_title)
        self.play_pause_button.setEnabled(False)
        self.status_label.setText("Ready")
        self.play_pause_button.setText("▶")
    
    def toggle_play_pause(self):
        """Toggle play/pause."""
        new_state = self.player_service.toggle_pause()
        self.update_button_text(new_state)
    
    def update_button_text(self, state: str):
        """Update play/pause button text based on state."""
        if state == "playing":
            self.play_pause_button.setText("⏸")
            self.status_label.setText("Playing")
        elif state == "paused":
            self.play_pause_button.setText("▶")
            self.status_label.setText("Paused")
        elif state == "stopped":
            self.play_pause_button.setText("▶")
            self.status_label.setText("Stopped")
        elif state == "error":
            self.play_pause_button.setText("⏹")
            self.status_label.setText("Error")
    
    def on_state_changed(self, state: str):
        """Handle state change from player service."""
        self.update_button_text(state)
    
    def on_error(self, error_msg: str):
        """Handle error from player service."""
        self.status_label.setText(f"Error: {error_msg}")
    
    def on_volume_changed(self, value: int):
        """Handle volume slider change."""
        self.volume_label.setText(f"{value}%")
        self.player_service.set_volume(value)
    
    def on_volume_service_changed(self, value: int):
        """Handle volume change from service."""
        self.volume_slider.setValue(value)
        self.volume_label.setText(f"{value}%")
    
    def cleanup(self):
        """Clean up resources."""
        self.player_service.cleanup()
