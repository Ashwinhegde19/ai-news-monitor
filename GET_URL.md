# 🚀 GET YOUR LIVE URL - Railway.app Deployment

## ⚡ **DEPLOY NOW (5 MINUTES) - GET YOUR URL**

Your Git username: **ashwinhegde19**

### **Step 1: Create GitHub Repository** (2 minutes)
1. Go to [github.com](https://github.com) → Sign in
2. Click "New repository" → Name: `ai-news-monitor`
3. Don't initialize with README (we have one)
4. Click "Create repository"

### **Step 2: Push Your Code** (1 minute)
In your terminal, run:
```bash
cd ai_news_monitor
git branch -M main
git remote add origin https://github.com/ashwinhegde19/ai-news-monitor.git
git push -u origin main
```

### **Step 3: Deploy to Railway.app** (2 minutes)
1. Go to [railway.app](https://railway.app)
2. Click "Login with GitHub" (free)
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your `ai-news-monitor` repository
5. Railway auto-builds and deploys!

### **Step 4: Your Live URL!**
Railway will give you a URL like: `https://ai-news-monitor-abc123.up.railway.app`

## 🎯 **WHAT YOU GET:**

**Example URLs from Railway:**
- `https://ai-news-monitor-production.up.railway.app`
- `https://ai-news-monitor-xyz123.up.railway.app`
- `https://ai-news-monitor-abc789.up.railway.app`

**Your URL format:** `https://[repo-name]-[random].up.railway.app`

## ⚙️ **Configure Email First**

Before deploying, edit `config/settings.py`:
```python
EMAIL_SENDER = "your_email@gmail.com"
EMAIL_PASSWORD = "your_gmail_app_password"  # Get from myaccount.google.com/apppasswords
EMAIL_RECIPIENTS = ["your_email@example.com"]
```

## 🎊 **SUCCESS!**

Once deployed, your monitor runs 24/7 and within 1 hour you'll receive email notifications about latest LLM developments!

**Your live URL will be live at: `https://ai-news-monitor-[random].up.railway.app`**