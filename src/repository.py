"""
Repository pattern implementation for radio stations.
"""
import sqlite3
from typing import List, Optional
from datetime import datetime
from .models import RadioStation


class StationRepository:
    """Repository for managing radio station persistence."""
    
    def __init__(self, db_path: str = "radio_stations.db"):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        """Initialize the database schema."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS stations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    url TEXT NOT NULL UNIQUE,
                    title TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)
            conn.commit()
    
    def _row_to_station(self, row: tuple) -> RadioStation:
        """Convert a database row to a RadioStation entity."""
        return RadioStation(
            id=row[0],
            url=row[1],
            title=row[2],
            created_at=datetime.fromisoformat(row[3])
        )
    
    def get_all(self) -> List[RadioStation]:
        """Get all radio stations."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT id, url, title, created_at FROM stations ORDER BY created_at DESC"
            )
            return [self._row_to_station(row) for row in cursor.fetchall()]
    
    def get_by_id(self, station_id: int) -> Optional[RadioStation]:
        """Get a radio station by ID."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT id, url, title, created_at FROM stations WHERE id = ?",
                (station_id,)
            )
            row = cursor.fetchone()
            return self._row_to_station(row) if row else None
    
    def add(self, station: RadioStation) -> RadioStation:
        """Add a new radio station."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                """INSERT INTO stations (url, title, created_at) 
                   VALUES (?, ?, ?)""",
                (station.url, station.title, station.created_at.isoformat())
            )
            station.id = cursor.lastrowid
            conn.commit()
            return station
    
    def delete(self, station_id: int) -> bool:
        """Delete a radio station by ID."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "DELETE FROM stations WHERE id = ?",
                (station_id,)
            )
            conn.commit()
            return cursor.rowcount > 0
    
    def update(self, station: RadioStation) -> bool:
        """Update an existing radio station."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                """UPDATE stations 
                   SET url = ?, title = ?, created_at = ?
                   WHERE id = ?""",
                (station.url, station.title, station.created_at.isoformat(), station.id)
            )
            conn.commit()
            return cursor.rowcount > 0
