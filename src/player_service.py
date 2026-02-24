"""
Audio player service for streaming radio.
"""
from PyQt6.QtCore import QObject, pyqtSignal, QUrl
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtGui import QGuiApplication


class PlayerService(QObject):
    """Service for managing audio playback."""
    
    state_changed = pyqtSignal(str)  # "playing", "paused", "stopped", "error"
    error_occurred = pyqtSignal(str)  # Error message
    volume_changed = pyqtSignal(int)  # Volume level (0-100)
    
    MAX_RETRIES = 3
    
    def __init__(self):
        super().__init__()
        self._player = QMediaPlayer()
        self._audio_output = QAudioOutput()
        self._player.setAudioOutput(self._audio_output)
        self._current_url = None
        self._retry_count = 0
        
        # Connect player signals
        self._player.playbackStateChanged.connect(self._on_state_changed)
        self._player.errorOccurred.connect(self._on_error)
        
        # Set default volume
        self._audio_output.setVolume(0.5)
    
    def _on_state_changed(self, state):
        """Handle playback state changes."""
        state_map = {
            QMediaPlayer.PlaybackState.PlayingState: "playing",
            QMediaPlayer.PlaybackState.PausedState: "paused",
            QMediaPlayer.PlaybackState.StoppedState: "stopped"
        }
        self.state_changed.emit(state_map.get(state, "stopped"))
    
    def _on_error(self, error):
        """Handle player errors with retry logic."""
        error_str = self._player.errorString()
        
        if self._retry_count < self.MAX_RETRIES:
            self._retry_count += 1
            self.play(self._current_url)  # Retry
        else:
            self._retry_count = 0
            self.error_occurred.emit(f"Stream error: {error_str}")
            self.state_changed.emit("error")
    
    def play(self, url: str):
        """Start playing a radio stream."""
        self._current_url = url
        self._retry_count = 0
        self._player.setSource(QUrl(url))
        self._player.play()
    
    def pause(self):
        """Pause playback."""
        self._player.pause()
    
    def resume(self):
        """Resume playback."""
        self._player.play()
    
    def stop(self):
        """Stop playback."""
        self._player.stop()
        self._current_url = None
    
    def toggle_pause(self) -> str:
        """Toggle between play and pause. Returns new state."""
        if self._player.playbackState() == QMediaPlayer.PlaybackState.PlayingState:
            self.pause()
            return "paused"
        else:
            self.resume()
            return "playing"
    
    def is_playing(self) -> bool:
        """Check if currently playing."""
        return self._player.playbackState() == QMediaPlayer.PlaybackState.PlayingState
    
    def is_paused(self) -> bool:
        """Check if currently paused."""
        return self._player.playbackState() == QMediaPlayer.PlaybackState.PausedState
    
    def set_volume(self, volume: int):
        """Set volume (0-100)."""
        volume = max(0, min(100, volume))
        self._audio_output.setVolume(volume / 100.0)
        self.volume_changed.emit(volume)
    
    def get_volume(self) -> int:
        """Get current volume (0-100)."""
        return int(self._audio_output.volume() * 100)
    
    def cleanup(self):
        """Clean up resources."""
        self._player.stop()
        self._player.setSource(None)
