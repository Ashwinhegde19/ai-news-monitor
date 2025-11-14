# 🤖 AI News Monitor

A CrewAI-powered AI news monitoring system that automatically tracks the latest developments in Large Language Models (LLMs) from multiple sources and sends you email notifications.

## ✨ Features

- **🤖 Multi-Agent Architecture**: Powered by CrewAI for intelligent coordination
- **📰 Multi-Source Monitoring**: Tracks Hugging Face blog and ArXiv research papers
- **🎯 Smart Filtering**: Intelligent keyword matching for GPT, Claude, LLaMA, and other LLMs
- **📧 Email Notifications**: Professional email alerts with categorized content
- **⏰ Automated Scheduling**: Hourly monitoring with robust error handling
- **📊 Analytics & Logging**: Comprehensive logging and monitoring result tracking
- **🔧 Configurable**: Easy customization of keywords, sources, and notification settings

## 🚀 Quick Start

### 1. Setup

```bash
# Make the setup script executable
chmod +x setup.sh

# Run the setup script
./setup.sh
```

### 2. Configure Email Settings

Edit `config/settings.py` with your email configuration:

```python
EMAIL_SENDER = "your_email@gmail.com"
EMAIL_PASSWORD = "your_app_password"  # Use Gmail App Password
EMAIL_RECIPIENTS = ["recipient@example.com"]
```

### 3. Test the System

```bash
python3 main.py test
```

### 4. Run Manual Monitoring

```bash
python3 main.py manual
```

### 5. Start Scheduled Monitoring

```bash
python3 main.py schedule
```

## 📋 System Requirements

- Python 3.8 or higher
- Internet connection for monitoring
- Gmail account with App Password (for notifications)
- Minimum 100MB disk space for logs and data

## 🔧 Configuration

### Email Configuration

The system uses SMTP for email notifications. For Gmail users:

1. Enable 2-Factor Authentication on your Gmail account
2. Generate an App Password: https://myaccount.google.com/apppasswords
3. Use the App Password (not your regular password) in the configuration

### Keywords & Sources

Modify `config/settings.py` to customize:

```python
KEYWORDS = ["GPT", "Claude", "LLaMA", "LLM", "large language model"]

# Add more ArXiv categories
ARXIV_CATEGORIES = ["cs.CL", "cs.LG", "cs.AI", "stat.ML"]

# Change monitoring frequency
MONITORING_INTERVAL_HOURS = 1
```

## 📊 Usage Commands

| Command | Description |
|---------|-------------|
| `python3 main.py test` | Test all system components |
| `python3 main.py manual` | Run a single monitoring cycle |
| `python3 main.py schedule` | Start the monitoring service |
| `python3 main.py status` | Show current system status |

## 🏗️ System Architecture

```
ai_news_monitor/
├── agents/                 # CrewAI agents
│   ├── huggingface_monitor.py    # Hugging Face blog monitor
│   ├── arxiv_monitor.py         # ArXiv research monitor
│   ├── news_processor.py        # Content filtering & processing
│   └── email_notifier.py        # Email notification system
├── config/
│   └── settings.py              # Configuration settings
├── utils/
│   └── __init__.py              # Utility functions
├── data/                       # Monitoring results and logs
├── main.py                    # Main application entry point
├── scheduler.py               # Automated scheduling system
├── crew.py                    # CrewAI crew coordination
└── setup.sh                  # Automated setup script
```

## 🎯 Agent Overview

### 1. HuggingFace Monitor Agent
- **Role**: Monitors Hugging Face blog for LLM news and model releases
- **Input**: Blog posts and announcements
- **Output**: Filtered list of relevant articles with metadata
- **Keywords**: GPT, Claude, LLaMA, OpenAI, Anthropic, etc.

### 2. ArXiv Monitor Agent
- **Role**: Tracks latest research papers in LLM field
- **Input**: ArXiv papers in relevant categories
- **Output**: Recent research papers with abstracts and authors
- **Focus**: Last 7 days of publications

### 3. News Processor Agent
- **Role**: Filters, scores, and processes collected content
- **Input**: Articles from multiple sources
- **Output**: Ranked list of most relevant content
- **Features**: Duplicate removal, relevance scoring, summary generation

### 4. Email Notifier Agent
- **Role**: Sends professional email notifications
- **Input**: Processed news items and reports
- **Output**: Formatted email with categorized content
- **Features**: Professional formatting, statistics, actionable links

## 📈 Notification Format

Email notifications include:

- **📊 Quick Stats**: Source breakdown and total items
- **🔝 Top Highlights**: Highest-scoring content with metadata
- **📋 All Updates**: Complete list of relevant items
- **🔗 Links**: Direct links to sources
- **⏰ Metadata**: Authors, dates, relevance scores

Example notification:
```
🤖 AI NEWS MONITORING ALERT
==================================================
Generated: 2024-11-14 13:14:00 UTC
Sources: Hugging Face Blog, ArXiv Research

📊 QUICK STATS
• Total Updates: 5
• Hugging Face: 3
• ArXiv Papers: 2

🔝 TOP HIGHLIGHTS
1. OpenAI Releases GPT-5
   Source: Hugging Face Blog | Score: 9
   Keywords: GPT, OpenAI
   Link: https://huggingface.co/blog/gpt5
```

## 🔍 Monitoring Sources

### Hugging Face Blog
- URL: https://huggingface.co/blog
- Content: Model releases, announcements, community updates
- Frequency: Checked every hour
- Focus: Practical implementations and industry news

### ArXiv Research Papers
- Categories: cs.CL, cs.LG, cs.AI
- Content: Latest research in language models and AI
- Time Range: Last 7 days
- Focus: Academic research and breakthrough studies

## 🛠️ Troubleshooting

### Common Issues

#### Email Not Sending
1. Check SMTP settings in `config/settings.py`
2. Verify App Password (not regular password) for Gmail
3. Test with: `python3 -c "from agents.email_notifier import email_agent; email_agent.send_test_email()"`

#### No News Found
1. Check internet connectivity
2. Verify keywords in configuration
3. Run manual test: `python3 main.py manual`

#### High CPU Usage
1. Normal during monitoring cycles
2. Check `data/` directory for excessive logs
3. Consider reducing monitoring frequency

### Logs Location
- Application logs: `data/app.log`
- Monitoring results: `data/monitoring_result_*.json`
- Scheduler logs: `data/monitor.log`

## 🔒 Security Considerations

1. **Email Security**: Use App Passwords, not regular passwords
2. **File Permissions**: Restrict access to configuration files
3. **Network**: All requests use HTTPS where possible
4. **Data**: Personal data is not stored or transmitted

## 🧪 Development

### Adding New Sources

1. Create a new agent in `agents/` directory
2. Follow the existing agent pattern
3. Add the agent to the crew in `crew.py`
4. Update configuration in `config/settings.py`

### Customizing Keywords

Edit `config/settings.py`:
```python
KEYWORDS = [
    "GPT", "Claude", "LLaMA", "LLM",
    "large language model", "transformer",
    "OpenAI", "Anthropic", "Meta AI"
]
```

### Changing Notification Frequency

Edit `config/settings.py`:
```python
MONITORING_INTERVAL_HOURS = 1  # Change to desired hours
```

## 📞 Support

For issues or questions:

1. Check the logs in `data/` directory
2. Run system test: `python3 main.py test`
3. Review configuration in `config/settings.py`
4. Check internet connectivity and firewall settings

## 📄 License

This project is open source. Feel free to modify and distribute according to your needs.

---

**Happy monitoring! 🤖📧✨**