# 🚀 FREE DEPLOYMENT GUIDE - AI News Monitor

Deploy your AI News Monitoring Agent on **100% free platforms** with step-by-step instructions.

## 🎯 **RECOMMENDED FREE DEPLOYMENT OPTIONS**

### 1. **🚀 Railway.app (Easiest - Recommended)**

**Free Tier:** $5/month credit, 500 hours/month, never expires

**Why Railway?**
- ✅ Zero configuration needed
- ✅ Automatic deployments from GitHub
- ✅ Built-in scheduling support
- ✅ Free SSL certificates
- ✅ No credit card required for basic plan

#### **Step-by-Step Deployment:**

**1. Prepare Your Repository:**
```bash
# Create a new GitHub repository
git init
git add .
git commit -m "Initial AI News Monitor"
git branch -M main
git remote add origin https://github.com/yourusername/ai-news-monitor.git
git push -u origin main
```

**2. Deploy on Railway:**
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub (free)
3. Click "Deploy from GitHub repo"
4. Select your `ai-news-monitor` repository
5. Railway auto-detects it's a Python app

**3. Configure Environment Variables:**
In Railway dashboard → Variables tab:
```
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
EMAIL_RECIPIENTS=recipient@example.com
MONITORING_INTERVAL_HOURS=1
KEYWORDS=GPT,Claude,LLaMA,LLM,OpenAI,Anthropic
```

**4. Add Scheduled Job:**
Railway dashboard → Jobs tab → Add Job:
```bash
# Command to run every hour
0 * * * * python3 main.py manual
```

**5. Deploy:**
- Railway automatically builds and deploys
- Your app will be live at: `https://your-app.railway.app`

---

### 2. **⚡ Render.com (Good Alternative)**

**Free Tier:** 750 hours/month, auto-sleeps after 15 min inactivity

**Deployment Steps:**

**1. Create Render Web Service:**
1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Create Web Service → Connect GitHub repository
4. Configure:
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python3 main.py schedule`

**2. Add Environment Variables:**
Dashboard → Environment → Add:
```
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
EMAIL_RECIPIENTS=recipient@example.com
```

**3. Enable Always On (Free):**
- Upgrade to starter plan ($7/month) OR
- Use external cron service (cron-job.org)

**4. Setup External Cron (Free):**
1. Go to [cron-job.org](https://cron-job.org)
2. Create account
3. Create cron job:
   - URL: `https://your-app.render.com/manual`
   - Schedule: `0 * * * *` (every hour)

---

### 3. **🌩️ Google Cloud Run (Most Robust)**

**Free Tier:** 2 million requests/month, 400,000 GB-seconds/month

**Deployment Steps:**

**1. Install Google Cloud CLI:**
```bash
curl https://sdk.cloud.google.com | bash
exec -l $SHELL
gcloud init
```

**2. Create `Dockerfile`:**
```dockerfile
FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

RUN mkdir -p data
EXPOSE 8080

CMD ["python3", "main.py", "schedule"]
```

**3. Deploy:**
```bash
# Build and deploy
gcloud run deploy ai-news-monitor \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated

# Set environment variables
gcloud run services update ai-news-monitor \
  --update-env-vars EMAIL_SENDER=your_email@gmail.com,EMAIL_PASSWORD=your_app_password
```

**4. Setup Cloud Scheduler:**
```bash
# Create cron job to hit your service every hour
gcloud scheduler jobs create http ai-news-cron \
  --schedule="0 * * * *" \
  --uri="https://ai-news-monitor-xyz.a.run.app/manual" \
  --http-method=GET
```

---

### 4. **🅰️ AWS Lambda (Most Cost-Effective)**

**Free Tier:** 1 million requests/month, 400,000 GB-seconds

**Deployment Steps:**

**1. Create Lambda Function:**
1. AWS Console → Lambda → Create Function
2. Choose Python 3.12 runtime
3. Upload zip file with your code

**2. Create Lambda Layer for Dependencies:**
```bash
# Create layer package
mkdir python
pip install -r requirements.txt -t python/
zip -r dependencies.zip python/
```

**3. Setup CloudWatch Event Rule:**
1. CloudWatch → Rules → Create Rule
2. Schedule: `rate(1 hour)`
3. Target: Your Lambda function

---

### 5. **🔄 Replit (Simplest for Testing)**

**Free Tier:** Public repls always on, private repls sleep after inactivity

**Deployment Steps:**

**1. Import to Replit:**
1. Go to [replit.com](https://replit.com)
2. Create new Repl → Import from GitHub
3. Select your repository

**2. Install Dependencies:**
```bash
pip install -r requirements.txt
```

**3. Add Uptime Robot:**
- Use [Uptime Robot](https://uptimerobot.com) to ping your Repl every 14 minutes
- This keeps it alive and runs the monitoring

---

## 🔧 **DEPLOYMENT CHECKLIST**

### **Before Deployment:**
- [ ] Configure email settings in `config/settings.py`
- [ ] Test locally: `python3 demo.py`
- [ ] Test with email: `python3 main.py test`
- [ ] Push to GitHub repository

### **After Deployment:**
- [ ] Test the deployed service
- [ ] Verify email notifications are working
- [ ] Check logs for any errors
- [ ] Monitor for first few hours

### **Required Configuration:**
```python
# In config/settings.py
EMAIL_SENDER = "your_email@gmail.com"
EMAIL_PASSWORD = "your_gmail_app_password"  # Use App Password, not regular password
EMAIL_RECIPIENTS = ["recipient@example.com"]

# For security, these should be set as environment variables in production
```

---

## 📊 **DEPLOYMENT COMPARISON**

| Platform | Free Hours | Best For | Difficulty |
|----------|------------|----------|------------|
| **Railway.app** | 500h/month | Beginners | ⭐ Easy |
| **Render.com** | 750h/month | General use | ⭐⭐ Medium |
| **Google Cloud Run** | Unlimited* | Production | ⭐⭐⭐ Hard |
| **AWS Lambda** | 1M requests | Advanced | ⭐⭐⭐⭐ Expert |
| **Replit** | Always on** | Testing | ⭐ Easy |

*Within free tier limits  
**Public repls only

---

## 🎯 **RECOMMENDED DEPLOYMENT STRATEGY**

### **For Beginners: Railway.app**
1. **Pros:** Zero config, automatic deployments, great free tier
2. **Cons:** Limited to 500 hours/month
3. **Best for:** Personal use, testing, small-scale monitoring

### **For Production: Google Cloud Run**
1. **Pros:** Robust, scalable, never sleeps, enterprise-grade
2. **Cons:** Requires more setup
3. **Best for:** Serious monitoring, multiple users

### **For Testing: Replit**
1. **Pros:** Instant deployment, easy to modify
2. **Cons:** Sleeps after inactivity (unless public)
3. **Best for:** Development, experimentation

---

## 🚨 **IMPORTANT SETUP NOTES**

### **Gmail Setup (Required for Email):**
1. Enable 2-Factor Authentication
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Use App Password (not regular password) in configuration

### **Security Best Practices:**
1. Never commit email passwords to GitHub
2. Use environment variables for sensitive data
3. Regularly rotate email passwords
4. Monitor for suspicious activity

### **Monitoring Your Deployment:**
1. Check logs regularly: Most platforms provide log viewers
2. Test email notifications weekly
3. Monitor resource usage to stay within free limits
4. Set up uptime monitoring

---

## 🎉 **SUCCESS! YOUR AI NEWS MONITOR IS LIVE**

Once deployed, your AI News Monitor will:
- ✅ Run automatically every hour
- ✅ Fetch latest AI news from Hugging Face and ArXiv  
- ✅ Filter for GPT, Claude, LLaMA developments
- ✅ Send professional email notifications
- ✅ Work 24/7 without manual intervention

**Start receiving AI news alerts within 1 hour of deployment!**