from crewai import Agent
from crewai_tools import BaseTool
from typing import List, Dict, Any
import arxiv
from datetime import datetime, timedelta
from utils import NewsProcessor, DateUtils
from config.settings import ARXIV_CATEGORIES, ARXIV_KEYWORDS
from loguru import logger

class ArxivMonitorAgent(Agent):
    """CrewAI Agent for monitoring ArXiv for LLM research papers"""
    
    def __init__(self):
        super().__init__(
            role="ArXiv Research Monitor",
            goal="Monitor ArXiv for latest LLM research papers and breakthroughs",
            backstory="""You are an expert AI researcher who specializes in tracking 
            cutting-edge research in large language models from ArXiv. You excel at 
            identifying significant research papers that could impact the field of 
            natural language processing and AI.""",
            tools=[self._create_arxiv_tool()],
            verbose=True,
            allow_delegation=False,
            max_iter=3,
            memory=True
        )
        self.processor = NewsProcessor(ARXIV_KEYWORDS)
    
    def _create_arxiv_tool(self):
        """Create custom ArXiv search tool"""
        return self._arxiv_searcher
    
    def _arxiv_searcher(self) -> List[Dict[str, Any]]:
        """Search ArXiv for recent LLM papers"""
        try:
            logger.info("Searching ArXiv for LLM research papers...")
            
            # Calculate date range for recent papers (last 7 days)
            end_date = datetime.now()
            start_date = end_date - timedelta(days=7)
            
            # Build search query
            keywords_query = " OR ".join([f'"{keyword}"' for keyword in ARXIV_KEYWORDS])
            categories_query = " OR ".join([f'cat:{cat}' for cat in ARXIV_CATEGORIES])
            
            # Combine categories and keywords
            search_query = f"({categories_query}) AND ({keywords_query})"
            
            # Search ArXiv
            papers = arxiv.search(
                search_query=search_query,
                max_results=50,
                sort_by=arxiv.SortCriterion.SubmittedDate,
                sort_order=arxiv.SortOrder.Descending
            )
            
            articles = []
            for paper in papers:
                try:
                    # Parse publication date
                    published_date = paper.published
                    
                    # Check if paper is recent enough
                    if not DateUtils.is_within_hours(published_date, hours=168):  # 7 days
                        continue
                    
                    # Extract keywords from title and abstract
                    full_text = f"{paper.title} {paper.summary}"
                    keywords = self.processor.extract_keywords(full_text)
                    
                    article = {
                        'title': paper.title,
                        'url': paper.url,
                        'content': paper.summary,
                        'authors': [author.name for author in paper.authors],
                        'source': 'ArXiv',
                        'published_date': DateUtils.format_for_display(published_date),
                        'categories': paper.categories,
                        'keywords': keywords,
                        'paper_id': paper.entry_id.split('/')[-1]
                    }
                    
                    articles.append(article)
                    
                except Exception as e:
                    logger.warning(f"Error processing ArXiv paper: {str(e)}")
                    continue
            
            # Filter for relevant content
            relevant_papers = self.processor.filter_relevant_items(articles)
            
            logger.info(f"Found {len(relevant_papers)} relevant papers from ArXiv")
            return relevant_papers
            
        except Exception as e:
            logger.error(f"Error in ArXiv monitor: {str(e)}")
            return []
    
    def monitor_research(self) -> List[Dict[str, Any]]:
        """Main method to monitor ArXiv for research papers"""
        papers = self._arxiv_searcher()
        return papers

# Create the agent instance
arxiv_agent = ArxivMonitorAgent()