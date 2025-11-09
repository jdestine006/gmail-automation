# Gmail Automation Tool 📧🤖

An intelligent Gmail automation system that automatically marks unread emails as read, built with Python and the Gmail API.

## ✨ Features

- 🔄 **Automatic Email Processing**: Marks unread emails as read automatically
- ⏰ **Flexible Scheduling**: Configurable intervals (every 2 hours by default)
- 📊 **Smart Processing**: Handles up to 500 emails per run
- 📋 **Detailed Logging**: Complete audit trail of all operations
- 🛡️ **Error Handling**: Graceful error handling and recovery
- 🚀 **Background Operation**: Runs silently in the background
- 🔐 **Secure**: Uses OAuth2 authentication with Gmail API

## 🏗️ Architecture

The system consists of several components:

- **`automated_gmail.py`** - Main automation script with logging and error handling
- **`gmail_api.py`** - Core Gmail API wrapper functions
- **`googleapis.py`** - Authentication and service creation utilities
- **`gmail_daemon.py`** - Alternative daemon-style runner
- **`com.jdestine.gmail.automation.plist`** - macOS LaunchAgent configuration

## 📋 Prerequisites

- Python 3.7+
- Gmail API credentials (`client_secret.json`)
- macOS (for LaunchAgent scheduling)

## 🚀 Quick Start

### 1. Clone and Setup
```bash
git clone [your-repo-url]
cd gmail_api_python
python3 -m venv .
source bin/activate
pip install google-auth google-auth-oauthlib google-auth-httplib2 googleapis-common-protos
```

### 2. Configure Gmail API
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Gmail API
4. Create OAuth2 credentials
5. Download `client_secret.json` to project directory

### 3. Test the Setup
```bash
python3 automated_gmail.py --verbose --max-results 5
```

### 4. Install Automation (macOS)
```bash
cp com.jdestine.gmail.automation.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.jdestine.gmail.automation.plist
```

## ⚙️ Configuration

### Scheduling
Edit `com.jdestine.gmail.automation.plist`:
- Change `StartInterval` value (in seconds):
  - `900` = 15 minutes
  - `1800` = 30 minutes  
  - `3600` = 1 hour
  - `7200` = 2 hours (default)

### Email Volume
Modify `--max-results` parameter in the plist file (default: 500)

## 📊 Monitoring

### Check Status
```bash
launchctl list | grep gmail
```

### View Logs
```bash
tail -f logs/launchd_out.log
```

### Manual Run
```bash
source bin/activate
python3 automated_gmail.py --verbose
```

## 🛠️ Management Commands

### Start Automation
```bash
launchctl load ~/Library/LaunchAgents/com.jdestine.gmail.automation.plist
```

### Stop Automation
```bash
launchctl unload ~/Library/LaunchAgents/com.jdestine.gmail.automation.plist
```

### Restart After Changes
```bash
launchctl unload ~/Library/LaunchAgents/com.jdestine.gmail.automation.plist
cp com.jdestine.gmail.automation.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.jdestine.gmail.automation.plist
```

## 📁 Project Structure

```
gmail_api_python/
├── automated_gmail.py          # Main automation script
├── gmail_api.py                # Gmail API wrapper
├── googleapis.py               # Authentication utilities
├── gmail_daemon.py             # Alternative daemon runner
├── read_emails.py              # Interactive email reader
├── com.jdestine.gmail.automation.plist  # LaunchAgent config
├── run_gmail_automation.sh     # Shell wrapper script
├── logs/                       # Application logs
├── client_secret.json          # Gmail API credentials (not in repo)
└── token files/               # OAuth tokens (not in repo)
```

## 🔐 Security Notes

- **Never commit** `client_secret.json` or `token files/` to version control
- All sensitive files are excluded via `.gitignore`
- Uses OAuth2 for secure Gmail API access
- No passwords stored in code

## 🐛 Troubleshooting

### Common Issues

1. **Permission Denied**: Check file permissions with `chmod +x`
2. **API Quota Exceeded**: Increase intervals in plist configuration
3. **Authentication Failed**: Re-run authentication flow
4. **Service Won't Start**: Check logs in `logs/launchd_error.log`

### Debug Mode
```bash
python3 automated_gmail.py --verbose --max-results 10
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## ⚠️ Disclaimer

Use this tool responsibly. Always review what emails are being processed and ensure compliance with your organization's email policies.