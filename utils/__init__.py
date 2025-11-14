import re
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from urllib.parse import urljoin, urlparse
from loguru import logger
import hashlib
import json

class NewsProcessor:
    """Utility class for processing and filtering news content"""
    
    def __init__(self, keywords: List[str]):
        self.keywords = keywords
        self.processed_items = set()
    
    def extract_keywords(self, text: str) -> List[str]:
        """Extract relevant keywords from text"""
        found_keywords = []
        text_lower = text.lower()
        for keyword in self.keywords:
            if keyword.lower() in text_lower:
                found_keywords.append(keyword)
        return found_keywords
    
    def calculate_relevance_score(self, title: str, content: str) -> float:
        """Calculate relevance score based on keyword presence"""
        combined_text = f"{title} {content}".lower()
        score = 0
        for keyword in self.keywords:
            keyword_lower = keyword.lower()
            # Title matches get higher weight
            if keyword_lower in title.lower():
                score += 3
            # Content matches get lower weight
            if keyword_lower in content.lower():
                score += 1
        return score
    
    def is_duplicate(self, item: Dict[str, Any]) -> bool:
        """Check if item is a duplicate based on content hash"""
        content_hash = hashlib.md5(
            f"{item.get('title', '')}{item.get('content', '')}".encode()
        ).hexdigest()
        if content_hash in self.processed_items:
            return True
        self.processed_items.add(content_hash)
        return False
    
    def filter_relevant_items(self, items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Filter items based on relevance score and remove duplicates"""
        relevant_items = []
        for item in items:
            if self.is_duplicate(item):
                continue
                
            score = self.calculate_relevance_score(
                item.get('title', ''), 
                item.get('content', '')
            )
            
            if score > 0:
                item['relevance_score'] = score
                relevant_items.append(item)
        
        # Sort by relevance score (highest first)
        relevant_items.sort(key=lambda x: x['relevance_score'], reverse=True)
        return relevant_items

class DateUtils:
    """Utility class for date handling"""
    
    @staticmethod
    def parse_date(date_string: str) -> Optional[datetime]:
        """Parse various date formats"""
        formats = [
            '%Y-%m-%dT%H:%M:%SZ',
            '%Y-%m-%d %H:%M:%S',
            '%Y-%m-%d',
            '%a, %d %b %Y %H:%M:%S %Z',
            '%d %b %Y',
        ]
        
        for fmt in formats:
            try:
                return datetime.strptime(date_string, fmt)
            except ValueError:
                continue
        return None
    
    @staticmethod
    def is_within_hours(date_obj: datetime, hours: int = 24) -> bool:
        """Check if date is within specified hours"""
        now = datetime.utcnow()
        time_diff = now - date_obj
        return time_diff.total_seconds() <= (hours * 3600)
    
    @staticmethod
    def format_for_display(date_obj: datetime) -> str:
        """Format date for display in notifications"""
        return date_obj.strftime('%Y-%m-%d %H:%M:%S UTC')

class WebUtils:
    """Utility class for web scraping and HTTP requests"""
    
    @staticmethod
    def clean_text(text: str) -> str:
        """Clean HTML and normalize text"""
        import re
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', text)
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Strip whitespace
        return text.strip()
    
    @staticmethod
    def safe_get(url: str, timeout: int = 30) -> Optional[str]:
        """Safely get URL content with error handling"""
        try:
            import requests
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=timeout)
            response.raise_for_status()
            return response.text
        except Exception as e:
            logger.error(f"Failed to fetch {url}: {str(e)}")
            return None