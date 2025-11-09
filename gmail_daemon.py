#!/usr/bin/env python3
"""
Gmail Daemon - Continuously running background service
"""

import time
import signal
import sys
import os
from datetime import datetime
from automated_gmail import setup_logging, process_emails

class GmailDaemon:
    def __init__(self, interval_minutes=30):
        self.interval = interval_minutes * 60  # Convert to seconds
        self.running = True
        self.logger = setup_logging()
        
        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGTERM, self.signal_handler)
        signal.signal(signal.SIGINT, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully"""
        self.logger.info(f"Received signal {signum}, shutting down gracefully...")
        self.running = False
    
    def run(self):
        """Main daemon loop"""
        self.logger.info(f"Gmail daemon started, checking every {self.interval//60} minutes")
        
        while self.running:
            try:
                self.logger.info("🔄 Running scheduled email check...")
                summary = process_emails(max_results=50, verbose=False)
                
                if 'error' not in summary:
                    self.logger.info(f"✅ Check complete: {summary['marked_as_read']} emails processed")
                else:
                    self.logger.error(f"❌ Check failed: {summary['error']}")
                
                # Sleep in small intervals to allow for graceful shutdown
                slept = 0
                while slept < self.interval and self.running:
                    time.sleep(min(60, self.interval - slept))  # Sleep in 1-minute chunks
                    slept += min(60, self.interval - slept)
                    
            except KeyboardInterrupt:
                self.logger.info("Received keyboard interrupt, shutting down...")
                break
            except Exception as e:
                self.logger.error(f"Unexpected error: {e}")
                time.sleep(300)  # Wait 5 minutes before retrying
        
        self.logger.info("Gmail daemon stopped")

def main():
    # Parse interval from command line
    interval = 30  # Default 30 minutes
    
    if len(sys.argv) > 1:
        try:
            interval = int(sys.argv[1])
        except ValueError:
            print("Usage: python3 gmail_daemon.py [interval_minutes]")
            sys.exit(1)
    
    # Create daemon and run
    daemon = GmailDaemon(interval_minutes=interval)
    daemon.run()

if __name__ == "__main__":
    main()