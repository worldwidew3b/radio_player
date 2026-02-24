"""
Domain entities for the Radio Player application.
"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class RadioStation:
    """Represents a radio station entity."""
    id: Optional[int]
    url: str
    title: str
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
    
    @staticmethod
    def extract_title_from_url(url: str) -> str:
        """Extract a readable title from a URL."""
        try:
            from urllib.parse import urlparse
            parsed = urlparse(url)
            domain = parsed.netloc
            
            # Remove common prefixes/suffixes
            domain = domain.replace('www.', '')
            domain = domain.split('.')[0]
            
            # Capitalize and clean up
            title = domain.replace('-', ' ').replace('_', ' ').title()
            return title
        except Exception:
            return "Unknown Radio"
