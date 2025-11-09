#!/usr/bin/env python3
"""
Automated Gmail Email Processor
Marks unread emails as read automatically
"""

import os
import sys
import logging
from datetime import datetime
from gmail_api import init_gmail_service, get_email_messages, get_email_message_details, mark_email_as_read

# Setup logging
def setup_logging():
    """Setup logging to file for automation"""
    log_dir = "/Users/jdestine/Desktop/python-automate/gmail_api_python/logs"
    os.makedirs(log_dir, exist_ok=True)
    
    log_file = os.path.join(log_dir, "gmail_automation.log")
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(sys.stdout)  # Also print to console
        ]
    )
    return logging.getLogger(__name__)

def process_emails(max_results=20, verbose=False):
    """
    Process emails and mark unread ones as read
    
    Args:
        max_results (int): Maximum number of emails to process
        verbose (bool): Whether to print detailed output
    
    Returns:
        dict: Summary of processing results
    """
    logger = logging.getLogger(__name__)
    
    try:
        # Initialize Gmail service
        client_file = '/Users/jdestine/Desktop/python-automate/gmail_api_python/client_secret.json'
        service = init_gmail_service(client_file)
        logger.info("Successfully initialized Gmail service")
        
        # Get messages
        messages = get_email_messages(service, max_results=max_results)
        logger.info(f"Retrieved {len(messages)} messages")
        
        # Process messages
        processed_count = 0
        marked_as_read_count = 0
        already_read_count = 0
        error_count = 0
        
        for i, msg in enumerate(messages, 1):
            try:
                details = get_email_message_details(service, msg['id'])
                if details:
                    processed_count += 1
                    
                    if verbose:
                        logger.info(f"Processing message {i}/{len(messages)}: {details['subject'][:50]}...")
                    
                    # Check if message is unread
                    if 'UNREAD' in details['label']:
                        result = mark_email_as_read(service, msg['id'])
                        if result:
                            marked_as_read_count += 1
                            logger.info(f"✅ Marked as read: {details['subject'][:50]}...")
                        else:
                            error_count += 1
                            logger.error(f"❌ Failed to mark as read: {details['subject'][:50]}...")
                    else:
                        already_read_count += 1
                        if verbose:
                            logger.info(f"📖 Already read: {details['subject'][:50]}...")
                            
            except Exception as e:
                error_count += 1
                logger.error(f"Error processing message {msg['id']}: {e}")
        
        # Summary
        summary = {
            'total_messages': len(messages),
            'processed': processed_count,
            'marked_as_read': marked_as_read_count,
            'already_read': already_read_count,
            'errors': error_count,
            'timestamp': datetime.now().isoformat()
        }
        
        logger.info(f"📊 Summary: {marked_as_read_count} marked as read, {already_read_count} already read, {error_count} errors")
        return summary
        
    except Exception as e:
        logger.error(f"Fatal error in email processing: {e}")
        return {'error': str(e), 'timestamp': datetime.now().isoformat()}

def main():
    """Main function for command line execution"""
    logger = setup_logging()
    
    # Parse command line arguments
    verbose = '--verbose' in sys.argv or '-v' in sys.argv
    max_results = 20  # Default
    
    # Check for max-results argument
    for i, arg in enumerate(sys.argv):
        if arg == '--max-results' and i + 1 < len(sys.argv):
            try:
                max_results = int(sys.argv[i + 1])
            except ValueError:
                logger.error("Invalid max-results value. Using default 20.")
    
    logger.info("🚀 Starting automated Gmail processing")
    summary = process_emails(max_results=max_results, verbose=verbose)
    logger.info("✅ Gmail processing completed")
    
    return 0 if 'error' not in summary else 1

if __name__ == "__main__":
    sys.exit(main())