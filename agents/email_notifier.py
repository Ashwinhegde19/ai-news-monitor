from crewai import Agent
from typing import List, Dict, Any
import smtplib
from email.mime.text import MimeText
from email.mime.multipart import MimeMultipart
from datetime import datetime
from config.settings import (
    EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECIPIENTS, 
    SMTP_SERVER, SMTP_PORT
)
from loguru import logger

class EmailNotificationAgent(Agent):
    """CrewAI Agent for sending email notifications about AI news"""
    
    def __init__(self):
        super().__init__(
            role="Email Notification Manager",
            goal="Send timely and well-formatted email notifications about AI news",
            backstory="""You are an expert communication manager who specializes in 
            delivering important information through email. You ensure that notifications 
            are clear, informative, and professionally formatted to help busy professionals 
            stay updated on AI developments.""",
            verbose=True,
            allow_delegation=False,
            max_iter=1,
            memory=True
        )
    
    def send_notification_email(self, processed_items: List[Dict[str, Any]], report_summary: str) -> bool:
        """Send email notification with AI news"""
        try:
            logger.info("Preparing email notification...")
            
            # Check if we have items to send
            if not processed_items:
                logger.info("No items to send - skipping email")
                return True
            
            # Create email content
            subject, body = self._create_email_content(processed_items, report_summary)
            
            # Send email
            success = self._send_email(subject, body)
            
            if success:
                logger.info(f"Email notification sent to {len(EMAIL_RECIPIENTS)} recipients")
            else:
                logger.error("Failed to send email notification")
            
            return success
            
        except Exception as e:
            logger.error(f"Error in email notification: {str(e)}")
            return False
    
    def _create_email_content(self, processed_items: List[Dict[str, Any]], report_summary: str) -> tuple:
        """Create email subject and body content"""
        
        # Create subject line
        num_items = len(processed_items)
        if num_items == 1:
            subject = "🤖 New AI News Alert: 1 Update"
        else:
            subject = f"🤖 New AI News Alert: {num_items} Updates"
        
        # Add timeframe to subject
        now = datetime.now()
        subject += f" ({now.strftime('%m/%d %H:%M')})"
        
        # Create email body
        body_lines = []
        
        # Header
        body_lines.append("🤖 AI NEWS MONITORING ALERT")
        body_lines.append("=" * 50)
        body_lines.append(f"Generated: {now.strftime('%Y-%m-%d %H:%M:%S UTC')}")
        body_lines.append(f"Sources: Hugging Face Blog, ArXiv Research")
        body_lines.append("")
        
        # Quick stats
        hf_count = len([item for item in processed_items if item['source'] == 'Hugging Face Blog'])
        arxiv_count = len([item for item in processed_items if item['source'] == 'ArXiv'])
        
        body_lines.append("📊 QUICK STATS")
        body_lines.append(f"• Total Updates: {num_items}")
        body_lines.append(f"• Hugging Face: {hf_count}")
        body_lines.append(f"• ArXiv Papers: {arxiv_count}")
        body_lines.append("")
        
        # Top items section
        body_lines.append("🔝 TOP HIGHLIGHTS")
        body_lines.append("-" * 30)
        
        for i, item in enumerate(processed_items[:3], 1):  # Show top 3
            body_lines.append(f"{i}. {item['title']}")
            
            # Add metadata
            metadata = []
            metadata.append(f"Source: {item['source']}")
            metadata.append(f"Score: {item['relevance_score']}")
            
            if item['source'] == 'ArXiv' and item.get('authors'):
                authors = ', '.join(item['authors'][:2])
                if len(item['authors']) > 2:
                    authors += f" +{len(item['authors'])-2} more"
                metadata.append(f"Authors: {authors}")
            
            body_lines.append(f"   {' | '.join(metadata)}")
            
            if item.get('url'):
                body_lines.append(f"   Link: {item['url']}")
            
            if item.get('keywords'):
                body_lines.append(f"   Keywords: {', '.join(item['keywords'])}")
            
            body_lines.append("")
        
        # All items section (if more than 3)
        if len(processed_items) > 3:
            body_lines.append("📋 ALL UPDATES")
            body_lines.append("-" * 30)
            
            for i, item in enumerate(processed_items[3:], 4):  # Show remaining items
                body_lines.append(f"{i}. {item['title']} (Score: {item['relevance_score']})")
                if item.get('url'):
                    body_lines.append(f"   {item['url']}")
                body_lines.append("")
        
        # Footer
        body_lines.append("=" * 50)
        body_lines.append("🔄 Monitoring Status: Active")
        body_lines.append("⏰ Next Check: In 1 hour")
        body_lines.append("💡 This is an automated notification from your AI News Monitor")
        body_lines.append("")
        body_lines.append("To modify your notification preferences, update the config/settings.py file.")
        
        subject_line = subject
        email_body = "\n".join(body_lines)
        
        return subject_line, email_body
    
    def _send_email(self, subject: str, body: str) -> bool:
        """Send email using SMTP"""
        try:
            # Create message
            msg = MimeMultipart()
            msg['From'] = EMAIL_SENDER
            msg['To'] = ", ".join(EMAIL_RECIPIENTS)
            msg['Subject'] = subject
            msg.attach(MimeText(body, 'plain'))
            
            # Connect to server
            server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
            server.starttls()
            server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            
            # Send email
            text = msg.as_string()
            server.sendmail(EMAIL_SENDER, EMAIL_RECIPIENTS, text)
            server.quit()
            
            return True
            
        except Exception as e:
            logger.error(f"SMTP error: {str(e)}")
            return False
    
    def send_test_email(self) -> bool:
        """Send a test email to verify configuration"""
        test_items = [{
            'title': 'Test Notification',
            'content': 'This is a test email from your AI News Monitor',
            'source': 'System Test',
            'relevance_score': 1
        }]
        
        subject, body = self._create_email_content(test_items, "Test notification")
        
        try:
            success = self._send_email(subject, body)
            if success:
                logger.info("Test email sent successfully")
            return success
        except Exception as e:
            logger.error(f"Failed to send test email: {str(e)}")
            return False

# Create the agent instance
email_agent = EmailNotificationAgent()