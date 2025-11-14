from crewai import Agent
from typing import List, Dict, Any
from datetime import datetime
from utils import NewsProcessor
from config.settings import KEYWORDS
from loguru import logger

class NewsProcessorAgent(Agent):
    """CrewAI Agent for processing and filtering news content"""
    
    def __init__(self):
        super().__init__(
            role="News Content Processor",
            goal="Process and filter AI news content to identify the most relevant items",
            backstory="""You are an expert content analyst specializing in AI and LLM news. 
            Your role is to process raw news feeds, remove duplicates, score relevance, 
            and prepare high-quality summaries for notifications. You have deep knowledge 
            of AI terminology, model names, and research trends.""",
            verbose=True,
            allow_delegation=False,
            max_iter=2,
            memory=True
        )
        self.processor = NewsProcessor(KEYWORDS)
    
    def process_news_items(self, hf_items: List[Dict[str, Any]], arxiv_items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Process and combine news items from multiple sources"""
        try:
            logger.info("Processing news items from multiple sources...")
            
            # Combine all items
            all_items = hf_items + arxiv_items
            
            # Remove duplicates and filter relevance
            processed_items = self.processor.filter_relevant_items(all_items)
            
            # Add processing metadata
            for item in processed_items:
                item['processed_at'] = datetime.now().isoformat()
                item['processing_notes'] = self._generate_processing_notes(item)
            
            # Sort by relevance score and source priority
            processed_items.sort(key=lambda x: (x['relevance_score'], x['source'] == 'ArXiv'), reverse=True)
            
            logger.info(f"Processed {len(processed_items)} relevant news items")
            return processed_items
            
        except Exception as e:
            logger.error(f"Error in news processing: {str(e)}")
            return []
    
    def _generate_processing_notes(self, item: Dict[str, Any]) -> str:
        """Generate processing notes for an item"""
        notes = []
        
        # Source-specific notes
        if item['source'] == 'ArXiv':
            notes.append("Research paper - high academic value")
            if item.get('authors'):
                notes.append(f"Authors: {', '.join(item['authors'][:3])}{'...' if len(item['authors']) > 3 else ''}")
        
        elif item['source'] == 'Hugging Face Blog':
            notes.append("Industry news - practical implementation")
        
        # Keyword analysis
        keywords = item.get('keywords', [])
        if keywords:
            notes.append(f"Keywords: {', '.join(keywords)}")
        
        # Relevance score interpretation
        score = item.get('relevance_score', 0)
        if score >= 6:
            notes.append("High relevance - multiple keyword matches")
        elif score >= 3:
            notes.append("Medium relevance - title match found")
        else:
            notes.append("Low relevance - content match only")
        
        return " | ".join(notes)
    
    def generate_summary_report(self, processed_items: List[Dict[str, Any]]) -> str:
        """Generate a summary report of processed items"""
        if not processed_items:
            return "No new relevant AI news found in this monitoring cycle."
        
        report_lines = []
        report_lines.append("🤖 AI NEWS MONITORING REPORT")
        report_lines.append("=" * 50)
        report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append(f"Total Items: {len(processed_items)}")
        report_lines.append("")
        
        # Group by source
        hf_items = [item for item in processed_items if item['source'] == 'Hugging Face Blog']
        arxiv_items = [item for item in processed_items if item['source'] == 'ArXiv']
        
        if hf_items:
            report_lines.append(f"📰 HUGGING FACE BLOG ({len(hf_items)} items)")
            report_lines.append("-" * 30)
            for item in hf_items[:5]:  # Show top 5
                report_lines.append(f"• {item['title']}")
                if item.get('url'):
                    report_lines.append(f"  URL: {item['url']}")
                report_lines.append(f"  Score: {item['relevance_score']} | {item['processing_notes']}")
                report_lines.append("")
        
        if arxiv_items:
            report_lines.append(f"📚 ARXIV RESEARCH ({len(arxiv_items)} items)")
            report_lines.append("-" * 30)
            for item in arxiv_items[:5]:  # Show top 5
                report_lines.append(f"• {item['title']}")
                if item.get('url'):
                    report_lines.append(f"  URL: {item['url']}")
                if item.get('authors'):
                    report_lines.append(f"  Authors: {', '.join(item['authors'][:3])}{'...' if len(item['authors']) > 3 else ''}")
                report_lines.append(f"  Score: {item['relevance_score']} | {item['processing_notes']}")
                report_lines.append("")
        
        report_lines.append("=" * 50)
        report_lines.append("End of Report")
        
        return "\n".join(report_lines)
    
    def should_send_notification(self, processed_items: List[Dict[str, Any]], min_relevance_score: int = 3) -> bool:
        """Determine if notification should be sent based on content quality"""
        if not processed_items:
            return False
        
        # Check if we have high-quality items
        high_quality_items = [item for item in processed_items if item['relevance_score'] >= min_relevance_score]
        
        return len(high_quality_items) > 0

# Create the agent instance
news_processor_agent = NewsProcessorAgent()

# Additional utility function
def generate_processing_notes(item: Dict[str, Any]) -> str:
    """Utility function to generate processing notes"""
    return NewsProcessorAgent()._generate_processing_notes(item)