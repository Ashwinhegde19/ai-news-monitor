from crewai import Agent
from crewai_tools import BaseTool
from typing import List, Dict, Any
from bs4 import BeautifulSoup
from utils import WebUtils, NewsProcessor
from config.settings import HF_BLOG_URL, KEYWORDS
import re
from loguru import logger

class HuggingFaceMonitorAgent(Agent):
    """CrewAI Agent for monitoring Hugging Face blog for LLM news"""
    
    def __init__(self):
        super().__init__(
            role="Hugging Face News Monitor",
            goal="Monitor Hugging Face blog for latest LLM news and model releases",
            backstory="""You are an expert AI researcher specialized in tracking 
            developments in large language models. Your expertise lies in identifying 
            significant announcements, model releases, and research breakthroughs 
            from Hugging Face community.""",
            tools=[self._create_scraping_tool()],
            verbose=True,
            allow_delegation=False,
            max_iter=3,
            memory=True
        )
        self.processor = NewsProcessor(KEYWORDS)
    
    def _create_scraping_tool(self):
        """Create custom web scraping tool for Hugging Face"""
        return self._huggingface_scraper
    
    def _huggingface_scraper(self) -> List[Dict[str, Any]]:
        """Scrape Hugging Face blog for LLM-related content"""
        try:
            logger.info("Scraping Hugging Face blog...")
            content = WebUtils.safe_get(HF_BLOG_URL)
            
            if not content:
                logger.error("Failed to fetch Hugging Face blog content")
                return []
            
            soup = BeautifulSoup(content, 'html.parser')
            articles = []
            
            # Extract blog posts
            blog_posts = soup.find_all('article') or soup.find_all('div', class_='post')
            
            for post in blog_posts:
                try:
                    title_elem = post.find('h1') or post.find('h2') or post.find('h3')
                    link_elem = post.find('a')
                    
                    if not title_elem or not link_elem:
                        continue
                    
                    title = WebUtils.clean_text(title_elem.get_text())
                    url = link_elem.get('href', '')
                    if url and not url.startswith('http'):
                        url = HF_BLOG_URL.rstrip('/') + '/' + url.lstrip('/')
                    
                    # Extract summary/description
                    summary_elem = post.find('p') or post.find('div', class_='excerpt')
                    summary = WebUtils.clean_text(summary_elem.get_text()) if summary_elem else ""
                    
                    article = {
                        'title': title,
                        'url': url,
                        'content': summary,
                        'source': 'Hugging Face Blog',
                        'published_date': None,
                        'keywords': self.processor.extract_keywords(f"{title} {summary}")
                    }
                    
                    articles.append(article)
                    
                except Exception as e:
                    logger.warning(f"Error processing Hugging Face post: {str(e)}")
                    continue
            
            # Filter for relevant content
            relevant_articles = self.processor.filter_relevant_items(articles)
            
            logger.info(f"Found {len(relevant_articles)} relevant articles from Hugging Face")
            return relevant_articles
            
        except Exception as e:
            logger.error(f"Error in HuggingFace monitor: {str(e)}")
            return []
    
    def monitor_news(self) -> List[Dict[str, Any]]:
        """Main method to monitor Hugging Face for news"""
        articles = self._huggingface_scraper()
        return articles

# Create the agent instance
huggingface_agent = HuggingFaceMonitorAgent()