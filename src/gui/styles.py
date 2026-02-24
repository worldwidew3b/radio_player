"""
Application styles - Dark theme with neon purple accents.
"""

STYLESHEET = """
/* Global Styles */
QWidget {
    background-color: #121212;
    color: #FFFFFF;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 14px;
}

/* Main Window */
QMainWindow {
    background-color: #121212;
}

/* Station List */
QListWidget {
    background-color: #181818;
    border: 1px solid #282828;
    border-radius: 8px;
    padding: 8px;
    outline: none;
}

QListWidget::item {
    background-color: #282828;
    border-radius: 4px;
    padding: 12px;
    margin: 4px;
    border: 1px solid transparent;
}

QListWidget::item:selected {
    background-color: #8A2BE2;
    border: 1px solid #9D4EDD;
}

QListWidget::item:hover {
    background-color: #383838;
}

/* Buttons */
QPushButton {
    background-color: #8A2BE2;
    color: #FFFFFF;
    border: none;
    border-radius: 25px;
    padding: 12px 24px;
    font-weight: bold;
    font-size: 14px;
}

QPushButton:hover {
    background-color: #9D4EDD;
}

QPushButton:pressed {
    background-color: #7B1FA2;
}

QPushButton:disabled {
    background-color: #383838;
    color: #888888;
}

/* Primary Button */
QPushButton#primaryButton {
    background-color: #8A2BE2;
    min-width: 120px;
}

/* Danger Button */
QPushButton#dangerButton {
    background-color: #DC3545;
}

QPushButton#dangerButton:hover {
    background-color: #E63950;
}

/* Play/Pause Button - Large Center Button */
QPushButton#playPauseButton {
    background-color: #8A2BE2;
    min-width: 80px;
    min-height: 80px;
    max-width: 80px;
    max-height: 80px;
    border-radius: 40px;
    font-size: 16px;
}

QPushButton#playPauseButton:hover {
    background-color: #9D4EDD;
}

QPushButton#playPauseButton:pressed {
    background-color: #7B1FA2;
}

/* Volume Slider */
QSlider::groove:horizontal {
    background-color: #282828;
    height: 6px;
    border-radius: 3px;
}

QSlider::handle:horizontal {
    background-color: #8A2BE2;
    width: 16px;
    height: 16px;
    margin: -5px 0;
    border-radius: 8px;
}

QSlider::handle:horizontal:hover {
    background-color: #9D4EDD;
}

QSlider::sub-page:horizontal {
    background-color: #8A2BE2;
    border-radius: 3px;
}

/* Dialog */
QDialog {
    background-color: #181818;
}

QDialog QLabel {
    color: #FFFFFF;
}

/* Line Edit */
QLineEdit {
    background-color: #282828;
    border: 1px solid #383838;
    border-radius: 4px;
    padding: 10px;
    color: #FFFFFF;
    selection-background-color: #8A2BE2;
}

QLineEdit:focus {
    border: 1px solid #8A2BE2;
}

QLineEdit:hover {
    border: 1px solid #505050;
}

/* Labels */
QLabel {
    color: #FFFFFF;
}

QLabel#titleLabel {
    font-size: 24px;
    font-weight: bold;
    color: #8A2BE2;
}

QLabel#statusLabel {
    color: #B3B3B3;
    font-size: 12px;
}

QLabel#errorLabel {
    color: #DC3545;
    font-size: 12px;
}

/* Group Box */
QGroupBox {
    border: 1px solid #282828;
    border-radius: 8px;
    margin-top: 10px;
    padding-top: 10px;
    font-weight: bold;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px;
    color: #8A2BE2;
}

/* Scroll Area */
QScrollArea {
    border: none;
    background-color: transparent;
}

/* System Tray Menu */
QMenu {
    background-color: #181818;
    border: 1px solid #282828;
    border-radius: 8px;
    padding: 8px;
}

QMenu::item {
    padding: 8px 16px;
    color: #FFFFFF;
}

QMenu::item:selected {
    background-color: #8A2BE2;
    border-radius: 4px;
}

/* Tool Tip */
QToolTip {
    background-color: #282828;
    color: #FFFFFF;
    border: 1px solid #383838;
    border-radius: 4px;
    padding: 4px;
}

/* Progress Bar (for visualizer effect) */
QProgressBar {
    background-color: #282828;
    border: none;
    border-radius: 2px;
    height: 4px;
}

QProgressBar::chunk {
    background-color: #8A2BE2;
    border-radius: 2px;
}

/* Combo Box */
QComboBox {
    background-color: #282828;
    border: 1px solid #383838;
    border-radius: 4px;
    padding: 8px;
    color: #FFFFFF;
}

QComboBox:hover {
    border: 1px solid #8A2BE2;
}

QComboBox::drop-down {
    border: none;
    width: 20px;
}

QComboBox QAbstractItemView {
    background-color: #181818;
    border: 1px solid #282828;
    selection-background-color: #8A2BE2;
    color: #FFFFFF;
}
"""
