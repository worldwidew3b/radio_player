# Radio Player

Desktop application for streaming internet radio stations. Built with Python and PyQt6.

## Features

- Add and manage radio stations
- Stream HTTPS radio URLs
- Minimalist dark theme with neon purple accents (Spotify-like)
- System tray integration
- Volume control
- Pause/Resume playback
- Automatic retry on connection errors (3 attempts)
- URL validation (HTTPS required)

## Requirements

- Python 3.9+
- Windows 10/11 (optimized for Windows)

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python main.py
```

## Usage

1. Click **"+ Add Station"** to add a new radio stream
2. Enter the HTTPS URL of the radio stream (e.g., `https://live.lofiradio.ru/lofi_mp3_128`)
3. Optionally provide a title (auto-extracted from URL if not provided)
4. Click on a station in the list to start playing
5. Use the large center button to pause/resume
6. Adjust volume with the slider
7. Close the window to minimize to system tray
8. Double-click tray icon to restore

### Example Radio Streams

```
https://live.lofiradio.ru/lofi_mp3_128     (Lofi Radio)
https://waveretro.ru:8443/stream           (Wave Retro)
https://stream.zeno.fm/f3wvbbqmdg8uv       (Lofi Hip Hop)
```

## Project Structure

```
radio_player/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── README.md              # Documentation
└── src/
│   ├── models.py          # RadioStation entity
│   ├── repository.py      # StationRepository (data access)
│   ├── player_service.py  # Audio playback service
│   ├── validator.py       # Stream URL validation
│   └── gui/
│       ├── styles.py      # Dark theme stylesheet
│       ├── main_window.py # Main application window
│       ├── player_widget.py # Player controls widget
│       └── add_station_dialog.py # Add station dialog
```

## Architecture

The application follows the **Repository Pattern** to separate business logic from GUI:

```
┌─────────────────────────────────────────┐
│              GUI Layer                  │
│  (main_window, player_widget, dialog)   │
├─────────────────────────────────────────┤
│           Service Layer                 │
│  (player_service, validator)            │
├─────────────────────────────────────────┤
│         Repository Layer                │
│  (repository.py - SQLite)               │
├─────────────────────────────────────────┤
│           Domain Layer                  │
│  (models.py - RadioStation entity)      │
└─────────────────────────────────────────┘
```

### Components

| Component | Description |
|-----------|-------------|
| `RadioStation` | Domain entity representing a radio station |
| `StationRepository` | SQLite data access layer (CRUD operations) |
| `PlayerService` | Audio playback using Qt Multimedia |
| `StreamValidator` | URL format validation (HTTPS check) |
| `MainWindow` | Main application window with station list |
| `PlayerWidget` | Player controls (play/pause, volume) |
| `AddStationDialog` | Dialog for adding new stations |

## Security

- **Only HTTPS streams** are accepted (prevents MITM attacks)
- **URL format validation** before adding stations
- **No SSL bypass** - Qt Multimedia handles SSL at playback time
- **Connection errors** handled gracefully with retry logic

## Error Handling

- **Retry logic**: Automatically retries failed streams (3 attempts)
- **User notifications**: Shows error messages when stream is unavailable
- **Graceful degradation**: Application remains functional if one stream fails

## Database

Stations are stored in SQLite database (`radio_stations.db`):

```sql
CREATE TABLE stations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    url TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    created_at TEXT NOT NULL
)
```

## Visual Theme

Dark theme with neon purple accents (`#8A2BE2`):

- Background: `#121212` (dark gray)
- Panels: `#181818`
- Elements: `#282828`
- Accent: `#8A2BE2` (purple neon)
- Text: `#FFFFFF`
