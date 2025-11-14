from crewai import Crew, Task, Process
from typing import List, Dict, Any
from agents.huggingface_monitor import huggingface_agent
from agents.arxiv_monitor import arxiv_agent
from agents.news_processor import news_processor_agent
from agents.email_notifier import email_agent
from loguru import logger
from datetime import datetime
import json

class AINewsMonitoringCrew:
    """Main crew that coordinates all agents for AI news monitoring"""
    
    def __init__(self):
        self.huggingface_agent = huggingface_agent
        self.arxiv_agent = arxiv_agent
        self.news_processor_agent = news_processor_agent
        self.email_agent = email_agent
        
    def create_monitoring_tasks(self) -> List[Task]:
        """Create tasks for the crew to execute"""
        
        # Task 1: Monitor Hugging Face
        hf_task = Task(
            description="Monitor Hugging Face blog for the latest LLM news and model releases. Focus on GPT, Claude, LLaMA, and other significant model announcements. Return a comprehensive list of relevant articles with titles, URLs, summaries, and detected keywords.",
            agent=self.huggingface_agent,
            expected_output="List of relevant Hugging Face blog posts with metadata including title, URL, content summary, keywords, and source information."
        )
        
        # Task 2: Monitor ArXiv
        arxiv_task = Task(
            description="Monitor ArXiv for the latest research papers related to large language models. Focus on papers published in the last 7 days that contain keywords like 'language model', 'transformer', 'GPT', 'BERT', 'LLM'. Return papers with titles, authors, abstracts, URLs, and detected keywords.",
            agent=self.arxiv_agent,
            expected_output="List of recent ArXiv research papers with metadata including title, authors, abstract, URL, publication date, and keywords."
        )
        
        # Task 3: Process and Filter News
        processing_task = Task(
            description="Process and filter the collected news items from both Hugging Face and ArXiv. Remove duplicates, calculate relevance scores based on keyword matches, and generate a summary report. Prioritize items with high relevance scores and prepare them for notification.",
            agent=self.news_processor_agent,
            expected_output="Processed and filtered list of news items with relevance scores, removal of duplicates, and a comprehensive summary report."
        )
        
        # Task 4: Send Email Notification
        notification_task = Task(
            description="Send an email notification with the processed news items. Create a professional email with the top highlights, statistics, and all relevant news items. Include proper formatting, metadata, and actionable links.",
            agent=self.email_agent,
            expected_output="Confirmation of email sent successfully with recipient information and notification status."
        )
        
        return [hf_task, arxiv_task, processing_task, notification_task]
    
    def run_monitoring_cycle(self) -> Dict[str, Any]:
        """Run a complete monitoring cycle"""
        try:
            logger.info("Starting AI news monitoring cycle...")
            
            # Create tasks
            tasks = self.create_monitoring_tasks()
            
            # Create and run crew
            crew = Crew(
                agents=[self.huggingface_agent, self.arxiv_agent, 
                       self.news_processor_agent, self.email_agent],
                tasks=tasks,
                process=Process.sequential,
                verbose=True,
                memory=True,
                cache=True,
                max_rpm=10
            )
            
            # Execute crew
            result = crew.kickoff()
            
            # Process result
            monitoring_result = {
                'success': True,
                'timestamp': datetime.now().isoformat(),
                'cycle_duration': 'completed',
                'agents_executed': len(tasks),
                'result': str(result) if result else None
            }
            
            logger.info("AI news monitoring cycle completed successfully")
            return monitoring_result
            
        except Exception as e:
            logger.error(f"Error in monitoring cycle: {str(e)}")
            return {
                'success': False,
                'timestamp': datetime.now().isoformat(),
                'error': str(e),
                'agents_executed': 0
            }
    
    def run_individual_monitoring(self) -> Dict[str, Any]:
        """Run monitoring with individual agent execution for better control"""
        try:
            logger.info("Starting individual agent monitoring...")
            
            results = {
                'success': True,
                'timestamp': datetime.now().isoformat(),
                'huggingface_results': [],
                'arxiv_results': [],
                'processed_items': [],
                'email_sent': False,
                'error': None
            }
            
            # Step 1: Monitor Hugging Face
            logger.info("Step 1: Monitoring Hugging Face...")
            hf_results = self.huggingface_agent.monitor_news()
            results['huggingface_results'] = hf_results
            logger.info(f"Found {len(hf_results)} items from Hugging Face")
            
            # Step 2: Monitor ArXiv
            logger.info("Step 2: Monitoring ArXiv...")
            arxiv_results = self.arxiv_agent.monitor_research()
            results['arxiv_results'] = arxiv_results
            logger.info(f"Found {len(arxiv_results)} papers from ArXiv")
            
            # Step 3: Process and filter
            logger.info("Step 3: Processing and filtering news...")
            processed_items = self.news_processor_agent.process_news_items(hf_results, arxiv_results)
            results['processed_items'] = processed_items
            logger.info(f"Processed {len(processed_items)} relevant items")
            
            # Step 4: Generate report and send email if needed
            if processed_items:
                logger.info("Step 4: Generating report and sending notification...")
                report = self.news_processor_agent.generate_summary_report(processed_items)
                
                # Send email if content is relevant
                if self.news_processor_agent.should_send_notification(processed_items):
                    email_success = self.email_agent.send_notification_email(processed_items, report)
                    results['email_sent'] = email_success
                    logger.info(f"Email notification: {'Sent' if email_success else 'Failed'}")
                else:
                    logger.info("No high-quality content found - skipping email")
            else:
                logger.info("Step 4: No relevant items found - skipping notification")
            
            return results
            
        except Exception as e:
            logger.error(f"Error in individual monitoring: {str(e)}")
            return {
                'success': False,
                'timestamp': datetime.now().isoformat(),
                'error': str(e)
            }
    
    def test_system(self) -> Dict[str, Any]:
        """Test the entire system"""
        logger.info("Testing AI news monitoring system...")
        
        try:
            # Test individual components
            logger.info("Testing Hugging Face monitor...")
            hf_test = self.huggingface_agent.monitor_news()
            
            logger.info("Testing ArXiv monitor...")
            arxiv_test = self.arxiv_agent.monitor_research()
            
            logger.info("Testing news processor...")
            processed_test = self.news_processor_agent.process_news_items(hf_test, arxiv_test)
            
            logger.info("Testing email configuration...")
            email_test = self.email_agent.send_test_email()
            
            return {
                'success': True,
                'test_results': {
                    'huggingface_monitor': len(hf_test) if hf_test else 0,
                    'arxiv_monitor': len(arxiv_test) if arxiv_test else 0,
                    'news_processor': len(processed_test) if processed_test else 0,
                    'email_sender': email_test
                },
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"System test failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }

# Create the main crew instance
ai_news_crew = AINewsMonitoringCrew()