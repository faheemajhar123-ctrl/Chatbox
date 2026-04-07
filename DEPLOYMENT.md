# 🚀 Deployment Guide - RAG Chatbot

This guide covers deploying your RAG chatbot to production.

---

## 📋 Deployment Options

### Option 1: Streamlit Cloud (RECOMMENDED - Easiest)
### Option 2: Docker + Cloud Run / Render
### Option 3: AWS / Azure / GCP
### Option 4: Self-Hosted VPS

---

## 🌐 Option 1: Streamlit Cloud (Easiest)

### Step 1: Push Code to GitHub

```bash
# Initialize git repo
git init

# Create .gitignore
cat > .gitignore << EOF
.env
__pycache__/
*.pyc
vector_db/
.DS_Store
EOF

# Commit and push
git add .
git commit -m "Add RAG chatbot"
git push origin main
```

### Step 2: Deploy to Streamlit Cloud

1. Go to https://streamlit.io/cloud
2. Click "New app"
3. Select your GitHub repo
4. Choose branch and file (`app.py`)
5. Click Deploy

### Step 3: Add Secrets

1. In app settings, go to "Secrets"
2. Add:
```
OPENAI_API_KEY = sk-...
```

3. The app will restart automatically

✅ **Your app is live!** Share the URL.

---

## 🐳 Option 2: Docker + Render (Fast Setup)

### Step 1: Create Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy app
COPY . .

# Expose port
EXPOSE 8501

# Run app
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Step 2: Create .dockerignore

```
.env
__pycache__
vector_db/
.git
.gitignore
README.md
```

### Step 3: Push to GitHub

```bash
git add Dockerfile .dockerignore
git commit -m "Add Docker setup"
git push origin main
```

### Step 4: Deploy to Render

1. Go to https://render.com
2. Click "New +"
3. Select "Web Service"
4. Connect your GitHub repo
5. Set build command: `pip install -r requirements.txt`
6. Set start command: `streamlit run app.py --server.port=10000 --server.address=0.0.0.0`
7. Add environment variable: `OPENAI_API_KEY`
8. Deploy!

✅ **App will be available in a few minutes**

---

## ☁️ Option 3: AWS Deployment (Scalable)

### Using AWS App Runner

```bash
# Step 1: Build and push Docker image to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin [YOUR_ECR_URI]

docker build -t rag-chatbot .
docker tag rag-chatbot:latest [YOUR_ECR_URI]/rag-chatbot:latest
docker push [YOUR_ECR_URI]/rag-chatbot:latest

# Step 2: Create App Runner service
aws apprunner create-service \
  --service-name rag-chatbot \
  --source-configuration RepositoryType=ECR,ImageRepository=arn:aws:ecr:us-east-1:[ACCOUNT]:repository/rag-chatbot \
  --instance-configuration InstanceRoleArn=arn:aws:iam::[ACCOUNT]:role/AppRunnerRole
```

---

## 🖥️ Option 4: Self-Hosted (Full Control)

### On Linux VPS (Ubuntu)

```bash
# SSH to server
ssh ubuntu@your_server.com

# Install Python and dependencies
sudo apt update
sudo apt install python3.11 python3-pip
sudo apt install git

# Clone repository
git clone https://github.com/yourusername/rag-chatbot.git
cd rag-chatbot

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up .env
cp .env.example .env
# Edit .env with your API key

# Run with gunicorn (production server)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### With Nginx Reverse Proxy

```nginx
# /etc/nginx/sites-available/rag-chatbot
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/rag-chatbot /etc/nginx/sites-enabled/
sudo systemctl restart nginx
```

---

## 🔒 Security Checklist

- [ ] Never commit `.env` file
- [ ] Use secrets manager for API keys
- [ ] Enable HTTPS (Let's Encrypt)
- [ ] Set up rate limiting
- [ ] Monitor API usage and costs
- [ ] Use environment variables for config
- [ ] Add authentication if needed
- [ ] Set up error logging
- [ ] Regular backups of vector DB
- [ ] Update dependencies regularly

---

## 💰 Cost Estimation

### Monthly Costs (100 users, 1000 queries/month)

| Component | Cost | Notes |
|-----------|------|-------|
| OpenAI API | $20-50 | ~100K tokens per query |
| Streamlit Cloud | Free | Free tier available |
| Vector DB | $0 | FAISS (local) |
| Server (if self-hosted) | $5-50 | VPS cost |
| Domain | $1-10 | Optional |
| **Total** | **$26-110/mo** | Scales with usage |

---

## 📊 Monitoring & Logging

### Track API Usage

```python
import logging
from datetime import datetime

logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Log queries
logger.info(f"Query: {question} | Tokens: {token_count} | User: {user_id}")
```

### Monitor Costs

```bash
# Check OpenAI usage
curl https://api.openai.com/v1/usage \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

---

## 🔄 CI/CD Pipeline (GitHub Actions)

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Streamlit

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Run tests
        run: |
          pip install -r requirements.txt
          # Add tests here if needed
      
      - name: Deploy to Streamlit
        run: |
          # Streamlit auto-deploys from GitHub
          echo "Deployed!"
```

---

## 🚨 Troubleshooting Deployment

| Issue | Solution |
|-------|----------|
| API key not found | Add to Secrets/Environment vars |
| Module import errors | Ensure all requirements.txt |
| Port already in use | Change port in config |
| Out of memory | Reduce chunk size or use smaller model |
| Slow responses | Add caching or use gpt-3.5-turbo |
| High costs | Monitor token usage, add limits |

---

## 📈 Scaling Strategies

### For High Traffic

1. **Use Vector DB in Cloud**
   - Migrate from FAISS to Pinecone/Weaviate
   - Better for distributed systems

2. **Add Caching**
   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=100)
   def cached_query(question):
       return rag.query(question)
   ```

3. **Load Balancing**
   - Run multiple instances behind load balancer
   - Auto-scale based on demand

4. **Asynchronous Processing**
   - Queue long-running tasks
   - Use Celery/RQ for background jobs

---

## 🎓 Production Checklist

- [ ] Error handling and logging
- [ ] Rate limiting and throttling
- [ ] API key rotation mechanism
- [ ] Database backups
- [ ] Monitoring and alerts
- [ ] Performance metrics
- [ ] Security audits
- [ ] User authentication
- [ ] HTTPS/SSL
- [ ] Graceful error messages

---

## 📚 Useful Commands

```bash
# Test app locally
streamlit run app.py

# Check logs
docker logs -f container_name

# Monitor resource usage
docker stats container_name

# Update dependencies
pip install --upgrade -r requirements.txt

# Run in background (Linux)
nohup streamlit run app.py > app.log 2>&1 &

# Kill background process
kill %1
```

---

## 🎯 Next Steps

1. ✅ Deploy to Streamlit Cloud (5 min)
2. ✅ Share your app URL
3. ✅ Gather user feedback
4. ✅ Optimize based on usage
5. ✅ Consider premium deployment if needed

---

**Happy deploying! 🚀**
