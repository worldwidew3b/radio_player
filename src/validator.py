"""
Stream validation utilities.
"""
import re
import logging
from typing import Tuple, Optional

logger = logging.getLogger(__name__)


class StreamValidator:
    """Validates radio stream URLs."""
    
    @classmethod
    def is_https(cls, url: str) -> bool:
        """Check if URL uses HTTPS."""
        return url.startswith("https://")
    
    @classmethod
    def is_valid_url(cls, url: str) -> bool:
        """Check if URL has valid format."""
        pattern = re.compile(
            r'^https://(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+'
            r'[a-zA-Z]{2,}(?::\d+)?(?:/.*)?$',
            re.IGNORECASE
        )
        return bool(pattern.match(url))
    
    @classmethod
    def validate_url_format(cls, url: str) -> Tuple[bool, Optional[str]]:
        """
        Validate URL format only.
        Returns (is_valid, error_message).
        
        Note: We only check format, not actual connectivity.
        Stream accessibility is checked at playback time.
        """
        if not url:
            return False, "URL cannot be empty"
        
        if not cls.is_https(url):
            return False, "Only HTTPS streams are supported for security"
        
        if not cls.is_valid_url(url):
            return False, "Invalid URL format"
        
        return True, None
    
    @classmethod
    def validate(cls, url: str) -> Tuple[bool, Optional[str]]:
        """
        Validate URL format only (no connectivity check).
        Returns (is_valid, error_message).
        
        Note: Actual stream accessibility is checked at playback time
        by Qt Multimedia. This avoids SSL/certificate issues during
        validation and speeds up adding stations.
        """
        return cls.validate_url_format(url)
