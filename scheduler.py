import schedule
import time
import threading
from datetime import datetime
from loguru import logger
from crew import ai_news_crew
from config.settings import MONITORING_INTERVAL_HOURS
import json
import os
from pathlib import Path

class MonitoringScheduler:
    """Scheduler for automated AI news monitoring"""
    
    def __init__(self):
        self.is_running = False
        self.monitoring_thread = None
        self.data_dir = Path("data")
        self.data_dir.mkdir(exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
    def _setup_logging(self):
        """Setup logging configuration"""
        logger.add(
            "data/monitor.log",
            rotation="1 day",
            retention="30 days",
            level="INFO",
            format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
        )
    
    def run_monitoring_cycle(self):
        """Run a single monitoring cycle"""
        try:
            logger.info("=" * 60)
            logger.info("Starting scheduled monitoring cycle")
            logger.info(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            logger.info("=" * 60)
            
            # Run the monitoring
            result = ai_news_crew.run_individual_monitoring()
            
            # Save result to file
            self._save_monitoring_result(result)
            
            if result['success']:
                logger.info(f"Monitoring cycle completed successfully")
                logger.info(f"Items processed: {len(result.get('processed_items', []))}")
                logger.info(f"Email sent: {result.get('email_sent', False)}")
            else:
                logger.error(f"Monitoring cycle failed: {result.get('error', 'Unknown error')}")
            
        except Exception as e:
            logger.error(f"Error in monitoring cycle: {str(e)}")
    
    def _save_monitoring_result(self, result):
        """Save monitoring result to file"""
        try:
            filename = f"data/monitoring_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            
            # Convert any non-serializable objects to strings
            serializable_result = {}
            for key, value in result.items():
                if isinstance(value, (list, dict, str, int, float, bool, type(None))):
                    serializable_result[key] = value
                else:
                    serializable_result[key] = str(value)
            
            with open(filename, 'w') as f:
                json.dump(serializable_result, f, indent=2)
            
            logger.info(f"Monitoring result saved to {filename}")
            
        except Exception as e:
            logger.error(f"Failed to save monitoring result: {str(e)}")
    
    def start_scheduled_monitoring(self):
        """Start the scheduled monitoring service"""
        if self.is_running:
            logger.warning("Monitoring scheduler is already running")
            return
        
        try:
            logger.info("Starting AI News Monitoring Scheduler...")
            logger.info(f"Monitoring interval: {MONITORING_INTERVAL_HOURS} hour(s)")
            
            # Schedule the monitoring task
            schedule.every(MONITORING_INTERVAL_HOURS).hours.do(self.run_monitoring_cycle)
            
            # Run initial monitoring cycle
            logger.info("Running initial monitoring cycle...")
            self.run_monitoring_cycle()
            
            self.is_running = True
            
            # Start scheduler in a separate thread
            self.monitoring_thread = threading.Thread(target=self._run_scheduler, daemon=True)
            self.monitoring_thread.start()
            
            logger.info("✅ AI News Monitoring Scheduler started successfully!")
            logger.info("Press Ctrl+C to stop the monitoring service")
            
        except Exception as e:
            logger.error(f"Failed to start monitoring scheduler: {str(e)}")
            self.is_running = False
    
    def _run_scheduler(self):
        """Run the scheduler loop"""
        try:
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        except Exception as e:
            logger.error(f"Scheduler error: {str(e)}")
    
    def stop_monitoring(self):
        """Stop the monitoring service"""
        if not self.is_running:
            logger.warning("Monitoring scheduler is not running")
            return
        
        logger.info("Stopping AI News Monitoring Scheduler...")
        self.is_running = False
        
        # Clear scheduled jobs
        schedule.clear()
        
        logger.info("✅ AI News Monitoring Scheduler stopped")
    
    def get_status(self):
        """Get current status of the monitoring service"""
        return {
            'is_running': self.is_running,
            'next_run': schedule.next_run(),
            'scheduled_jobs': len(schedule.jobs),
            'monitoring_interval': f"{MONITORING_INTERVAL_HOURS} hour(s)"
        }
    
    def run_manual_cycle(self):
        """Run a manual monitoring cycle"""
        logger.info("Running manual monitoring cycle...")
        self.run_monitoring_cycle()

# Create the scheduler instance
scheduler = MonitoringScheduler()

def signal_handler(signum, frame):
    """Handle shutdown signals gracefully"""
    logger.info("Received shutdown signal...")
    scheduler.stop_monitoring()
    exit(0)

def main():
    """Main function to run the monitoring service"""
    try:
        import signal
        
        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        # Start the monitoring service
        scheduler.start_scheduled_monitoring()
        
        # Keep the main thread alive
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("Received keyboard interrupt...")
            scheduler.stop_monitoring()
            
    except Exception as e:
        logger.error(f"Main function error: {str(e)}")

if __name__ == "__main__":
    main()