#!/usr/bin/env python3
"""
AI News Monitor - Main Application Entry Point
A CrewAI-powered system for monitoring AI news and research papers
"""

import sys
import os
import argparse
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from loguru import logger
from crew import ai_news_crew
from scheduler import scheduler
from config.settings import MONITORING_INTERVAL_HOURS

def setup_logging():
    """Setup logging configuration"""
    # Create data directory
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    # Configure logger
    logger.add(
        "data/app.log",
        rotation="1 day",
        retention="30 days",
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
    )

def print_banner():
    """Print application banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🤖 AI NEWS MONITOR 🤖                     ║
    ║           CrewAI-Powered AI News Monitoring System          ║
    ║                                                              ║
    ║  Monitoring Sources:                                         ║
    ║  • Hugging Face Blog                                         ║
    ║  • ArXiv Research Papers                                     ║
    ║                                                              ║
    ║  Focus: Large Language Models (GPT, Claude, LLaMA)          ║
    ║  Frequency: Every {} hour(s)                                          ║
    ║  Notifications: Email alerts                                 ║
    ╚══════════════════════════════════════════════════════════════╝
    """.format(MONITORING_INTERVAL_HOURS)
    print(banner)

def test_system():
    """Test the entire monitoring system"""
    print("🧪 Testing AI News Monitoring System...")
    print("=" * 50)
    
    try:
        result = ai_news_crew.test_system()
        
        if result['success']:
            print("✅ All tests passed!")
            print(f"📰 Hugging Face items found: {result['test_results']['huggingface_monitor']}")
            print(f"📚 ArXiv papers found: {result['test_results']['arxiv_monitor']}")
            print(f"🔧 Processed items: {result['test_results']['news_processor']}")
            print(f"📧 Email test: {'✅ Success' if result['test_results']['email_sender'] else '❌ Failed'}")
            
            if not result['test_results']['email_sender']:
                print("\n⚠️  Email test failed. Please check your email configuration in config/settings.py")
            
        else:
            print(f"❌ System test failed: {result.get('error', 'Unknown error')}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed with exception: {str(e)}")
        return False

def run_manual_monitoring():
    """Run a single manual monitoring cycle"""
    print("🔄 Running Manual Monitoring Cycle...")
    print("=" * 50)
    
    try:
        result = ai_news_crew.run_individual_monitoring()
        
        if result['success']:
            print("✅ Monitoring cycle completed successfully!")
            print(f"📰 Hugging Face items: {len(result.get('huggingface_results', []))}")
            print(f"📚 ArXiv papers: {len(result.get('arxiv_results', []))}")
            print(f"🔧 Processed items: {len(result.get('processed_items', []))}")
            print(f"📧 Email sent: {'Yes' if result.get('email_sent') else 'No'}")
        else:
            print(f"❌ Monitoring cycle failed: {result.get('error', 'Unknown error')}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Manual monitoring failed: {str(e)}")
        return False

def start_scheduled_monitoring():
    """Start the scheduled monitoring service"""
    print("🚀 Starting Scheduled Monitoring Service...")
    print("=" * 50)
    
    try:
        scheduler.start_scheduled_monitoring()
        print("\n📊 Monitoring service is now running!")
        print("💡 Press Ctrl+C to stop the service")
        print("📝 Check the 'data/' directory for logs and results")
        
        # Keep the main thread alive
        try:
            import signal
            signal.pause()  # Wait for signals
        except KeyboardInterrupt:
            print("\n🛑 Stopping monitoring service...")
            scheduler.stop_monitoring()
            print("✅ Service stopped successfully")
            
    except Exception as e:
        print(f"❌ Failed to start monitoring service: {str(e)}")
        return False
    
    return True

def show_status():
    """Show current status of the monitoring system"""
    print("📊 AI News Monitor Status")
    print("=" * 30)
    
    try:
        status = scheduler.get_status()
        print(f"🔄 Monitoring Active: {'Yes' if status['is_running'] else 'No'}")
        print(f"⏰ Next Run: {status['next_run']}")
        print(f"🔢 Scheduled Jobs: {status['scheduled_jobs']}")
        print(f"⏱️  Interval: {status['monitoring_interval']}")
        
    except Exception as e:
        print(f"❌ Could not get status: {str(e)}")

def main():
    """Main application entry point"""
    # Setup logging
    setup_logging()
    
    # Print banner
    print_banner()
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="AI News Monitor - CrewAI-powered AI news monitoring system",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py test                    # Test the entire system
  python main.py manual                  # Run a single monitoring cycle
  python main.py schedule                # Start scheduled monitoring service
  python main.py status                  # Show current status
        """
    )
    
    parser.add_argument(
        'command',
        choices=['test', 'manual', 'schedule', 'status'],
        help='Command to execute'
    )
    
    args = parser.parse_args()
    
    # Execute the requested command
    try:
        if args.command == 'test':
            success = test_system()
            sys.exit(0 if success else 1)
            
        elif args.command == 'manual':
            success = run_manual_monitoring()
            sys.exit(0 if success else 1)
            
        elif args.command == 'schedule':
            success = start_scheduled_monitoring()
            sys.exit(0 if success else 1)
            
        elif args.command == 'status':
            show_status()
            
    except KeyboardInterrupt:
        print("\n🛑 Operation cancelled by user")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        print(f"❌ Application error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()