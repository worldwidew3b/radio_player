"""
Main application window.
"""
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QListWidget, QListWidgetItem, QPushButton, QLabel,
    QSystemTrayIcon, QMenu, QMessageBox, QSplitter, QFrame
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QAction

from ..models import RadioStation
from ..repository import StationRepository
from ..player_service import PlayerService
from .add_station_dialog import AddStationDialog
from .player_widget import PlayerWidget
from .styles import STYLESHEET


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()
        self.repository = StationRepository()
        self.player_service = PlayerService()
        self.current_station = None

        self.setup_ui()
        self.setup_tray()
        self.load_stations()
    
    def setup_ui(self):
        """Set up the main window UI."""
        self.setWindowTitle("Radio Player")
        self.setMinimumSize(900, 600)
        self.setStyleSheet(STYLESHEET)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Left panel - Station list
        left_panel = self.create_left_panel()
        
        # Right panel - Player
        right_panel = self.create_right_panel()
        
        # Splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 2)
        splitter.setSizes([300, 600])
        
        main_layout.addWidget(splitter)
    
    def create_left_panel(self) -> QWidget:
        """Create the left panel with station list."""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setSpacing(10)
        layout.setContentsMargins(15, 15, 10, 15)
        
        # Header
        header = QLabel("📻 My Radio Stations")
        header.setObjectName("titleLabel")
        layout.addWidget(header)
        
        # Station list
        self.station_list = QListWidget()
        self.station_list.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.station_list.customContextMenuRequested.connect(self.show_context_menu)
        self.station_list.itemClicked.connect(self.on_station_selected)
        self.station_list.itemDoubleClicked.connect(self.on_station_double_clicked)
        layout.addWidget(self.station_list)
        
        # Add button
        self.add_button = QPushButton("+ Add Station")
        self.add_button.setObjectName("primaryButton")
        self.add_button.clicked.connect(self.add_station)
        layout.addWidget(self.add_button)
        
        return panel
    
    def create_right_panel(self) -> QWidget:
        """Create the right panel with player controls."""
        panel = QFrame()
        panel.setStyleSheet("background-color: #181818;")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Player widget
        self.player_widget = PlayerWidget(self.player_service)
        layout.addWidget(self.player_widget)
        
        return panel
    
    def setup_tray(self):
        """Set up system tray icon."""
        self.tray_icon = QSystemTrayIcon(self)

        # Create tray icon (using emoji as fallback)
        tray_menu = QMenu()

        show_action = QAction("Show", self)
        show_action.triggered.connect(self.show_window)

        quit_action = QAction("Quit", self)
        quit_action.triggered.connect(self.quit_app)

        tray_menu.addAction(show_action)
        tray_menu.addSeparator()
        tray_menu.addAction(quit_action)

        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.activated.connect(self.on_tray_activated)

        # Set tray icon using standard icon
        from PyQt6.QtGui import QIcon, QPixmap, QPainter, QColor, QPolygon
        from PyQt6.QtCore import QSize, QPoint
        
        # Create a simple colored icon
        pixmap = QPixmap(QSize(64, 64))
        pixmap.fill(QColor("#8A2BE2"))  # Purple background
        
        # Draw a simple play symbol
        painter = QPainter(pixmap)
        painter.setBrush(QColor("#FFFFFF"))
        painter.setPen(Qt.PenStyle.NoPen)
        # Triangle for play symbol
        triangle = QPolygon([QPoint(24, 20), QPoint(24, 44), QPoint(44, 32)])
        painter.drawPolygon(triangle)
        painter.end()
        
        icon = QIcon(pixmap)
        self.tray_icon.setIcon(icon)

        self.tray_icon.show()
    
    def show_window(self):
        """Show and activate the window."""
        self.showNormal()
        self.activateWindow()
    
    def on_tray_activated(self, reason):
        """Handle tray icon activation."""
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self.show_window()
    
    def load_stations(self):
        """Load stations from repository."""
        self.station_list.clear()
        stations = self.repository.get_all()
        
        for station in stations:
            item = QListWidgetItem(f"📻 {station.title}")
            item.setData(Qt.ItemDataRole.UserRole, station)
            self.station_list.addItem(item)
    
    def add_station(self):
        """Add a new station."""
        station, ok = AddStationDialog.get_station(self)

        if ok and station:
            # Validate URL format (connectivity checked at playback time)
            from ..validator import StreamValidator
            is_valid, error = StreamValidator.validate(station.url)
            
            if not is_valid:
                QMessageBox.warning(
                    self,
                    "Invalid URL",
                    f"Cannot add station:\n{error}"
                )
                return
            
            # Save to repository
            self.repository.add(station)
            self.load_stations()
            self.statusBar().showMessage("Station added successfully!")
    
    def on_station_selected(self, item: QListWidgetItem):
        """Handle station selection."""
        station = item.data(Qt.ItemDataRole.UserRole)
        if station:
            self.current_station = station
            self.player_widget.set_station(station.title)
            self.player_service.play(station.url)
    
    def on_station_double_clicked(self, item: QListWidgetItem):
        """Handle station double-click - ensure playback starts."""
        station = item.data(Qt.ItemDataRole.UserRole)
        if station:
            self.current_station = station
            self.player_widget.set_station(station.title)
            self.player_service.play(station.url)
    
    def show_context_menu(self, position):
        """Show context menu for station list."""
        item = self.station_list.itemAt(position)
        if not item:
            return
        
        station = item.data(Qt.ItemDataRole.UserRole)
        if not station:
            return
        
        menu = QMenu(self)
        
        play_action = menu.addAction("▶ Play")
        play_action.triggered.connect(lambda: self.play_station(station))
        
        menu.addSeparator()
        
        delete_action = menu.addAction("🗑 Delete")
        delete_action.triggered.connect(lambda: self.delete_station(station))
        
        menu.exec(self.station_list.mapToGlobal(position))
    
    def play_station(self, station: RadioStation):
        """Play a specific station."""
        self.current_station = station
        self.player_widget.set_station(station.title)
        self.player_service.play(station.url)
    
    def delete_station(self, station: RadioStation):
        """Delete a station."""
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Delete '{station.title}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.repository.delete(station.id)
            
            # Stop if currently playing
            if self.current_station and self.current_station.id == station.id:
                self.player_service.stop()
                self.player_widget.reset_station()
                self.current_station = None
            
            self.load_stations()
    
    def closeEvent(self, event):
        """Handle window close - minimize to tray."""
        if self.tray_icon.isVisible():
            self.hide()
            self.tray_icon.showMessage(
                "Radio Player",
                "Minimized to tray. Double-click to restore.",
                QSystemTrayIcon.MessageIcon.Information,
                2000
            )
            event.ignore()
        else:
            self.quit_app()
    
    def quit_app(self):
        """Quit the application."""
        self.player_service.cleanup()
        self.tray_icon.hide()
        QApplication = getattr(__import__('PyQt6.QtWidgets'), 'QApplication')
        QApplication.quit()
