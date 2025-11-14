# 🚀 REPLIT DEPLOYMENT - AI News Monitor

## ⚡ **DEPLOY TO REPLIT (2 MINUTES)**

### **Step 1: Get Your Files Ready** (30 seconds)
Your AI News Monitor is in the `/home/ashwin/Downloads/test1/ai_news_monitor/` folder. You need to download or copy these files to deploy.

### **Step 2: Deploy to Replit** (1 minute)
1. Go to [replit.com](https://replit.com)
2. Click "Sign Up" (free with Google/GitHub)
3. Click "Create Repl"
4. Choose "Import folder" or "Upload folder"
5. Upload the entire `ai_news_monitor` folder
6. Name it: `ai-news-monitor`

### **Step 3: Run Your Monitor** (30 seconds)
1. Click the "Run" button in Replit
2. Replit will automatically install dependencies
3. Your monitor starts running immediately!

### **Step 4: Get Your URL** 
Replit will give you a URL like: `https://ai-news-monitor-[random].replit.app`

This URL will be your live AI News Monitor!

---

## 🎯 **WHAT HAPPENS NEXT**

**Within 1 hour, your monitor will:**
- ✅ Start automatically (runs every hour)
- ✅ Fetch AI news from Hugging Face blog
- ✅ Monitor ArXiv for LLM research papers
- ✅ Send you email notifications
- ✅ Run 24/7 without interruption

**Your monitor URL format:**
```
https://ai-news-monitor-[random].replit.app
```

**Example:** `https://ai-news-monitor-abc123.replit.app`

---

## ⚙️ **EMAIL CONFIGURATION NEEDED**

Before deployment, edit `config/settings.py` in Replit:
```python
EMAIL_SENDER = "your_email@gmail.com"
EMAIL_PASSWORD = "your_gmail_app_password"
EMAIL_RECIPIENTS = ["your_email@example.com"]
```

**Get Gmail App Password:**
1. Go to [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
2. Generate app password (requires 2FA enabled)
3. Use that password in the config

---

## 🧪 **TEST YOUR DEPLOYMENT**

After deployment, test it in Replit console:
```bash
python3 main.py test      # Test all components
python3 demo.py           # See working demo
python3 main.py manual    # Manual monitoring cycle
```

---

## 🎊 **SUCCESS! YOUR AI NEWS MONITOR IS LIVE**

Once deployed, your monitor will:
- Run 24/7 automatically
- Send you hourly email notifications
- Only alert you about relevant LLM content (GPT, Claude, LLaMA)
- Handle errors gracefully
- Require zero maintenance

**Your live URL will be: `https://ai-news-monitor-[random].replit.app`**