#!/bin/bash

# Gmail Automation Wrapper Script
# This script sets up the environment and runs the Gmail automation

# Set working directory
cd /Users/jdestine/Desktop/python-automate/gmail_api_python

# Activate virtual environment
source bin/activate

# Run the Gmail automation script
python3 automated_gmail.py --max-results 50

# Log completion
echo "$(date): Gmail automation completed" >> logs/cron.log