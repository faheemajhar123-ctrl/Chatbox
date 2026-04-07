# 🚀 Quick Start Guide

Get the RAG Chatbot running in **5 minutes**!

---

## ⚡ Super Quick Start

### 1️⃣ Get API Key (2 min)
```bash
# Visit: https://platform.openai.com/api-keys
# Create a new API key (copy it)
```

### 2️⃣ Install & Run (3 min)
```bash
# Clone or download the project
cd rag_chatbot

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env and add your API key

# Run the app
streamlit run app.py
```

### 3️⃣ Use It! 🎉
- **Open:** http://localhost:8501
- **Upload:** PDF or website URL
- **Ask:** Your questions
- **Get:** AI answers with sources

---

## 📋 System Requirements

| Requirement | Version |
|-------------|---------|
| Python | 3.8+ |
| RAM | 4GB+ |
| Storage | 2GB+ |
| Internet | ✅ Required |

---

## 🔑 Getting OpenAI API Key

### Step 1: Create Account
```
1. Visit: https://platform.openai.com/signup
2. Sign up or login
3. Verify email
```

### Step 2: Generate Key
```
1. Go to: https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key (save it safely!)
4. Click "Regenerate" to reset if needed
```

### Step 3: Add to .env
```bash
# .env file
OPENAI_API_KEY=sk-your-key-here
MODEL=gpt-3.5-turbo
```

### Pricing
- **gpt-3.5-turbo:** ~$0.001-0.002 per query
- **gpt-4:** ~$0.03-0.06 per query
- First 100 USD free as new user

---

## 📁 Project Structure

```
rag_chatbot/
├── app.py                  # Main Streamlit UI ← START HERE
├── rag_pipeline.py         # Core RAG engine
├── advanced_features.py    # Extra features
├── requirements.txt        # Dependencies
├── .env                    # Your API key (keep secret!)
├── README.md               # Full documentation
├── DEPLOYMENT.md           # Deployment guide
├── examples.py             # Code examples
└── setup.py                # Automated setup
```

---

## 🎯 First Run Checklist

- [ ] Python 3.8+ installed
- [ ] API key obtained
- [ ] `.env` file created with API key
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Run `streamlit run app.py`
- [ ] Open http://localhost:8501

---

## 🎮 Using the Interface

### Tab 1: Upload & Learn
```
1. Click "Choose PDF file(s)"
2. Select PDF(s) from your computer
3. Click "📥 Process PDF(s)"
4. Wait for processing
```

### Tab 2: Chat
```
1. Type your question in the text area
2. Click "🚀 Ask Question"
3. See answer + sources
4. Continue conversation
```

### Tab 3: Advanced
```
1. Save/Load vector databases
2. Direct similarity search
3. View conversation stats
```

---

## ⚙️ Configuration

### Chunk Settings (in sidebar)
```
Chunk Size: 500 tokens (default)
Chunk Overlap: 50 tokens (default)

↑ Larger = more context, slower
↓ Smaller = faster, less context
```

### Model Selection (in sidebar)
```
gpt-3.5-turbo → Fast & cheap (default)
gpt-4         → More accurate
gpt-4-turbo   → Latest model
```

---

## 📚 Common Scenarios

### Upload a Single PDF
```
1. Go to "Upload & Learn"
2. Click file uploader
3. Select your PDF
4. Click "Process PDF(s)"
5. Confirmation shows success
```

### Load a Website
```
1. Go to "Upload & Learn"
2. Paste URL (must be complete: https://...)
3. Click "Load Website"
4. Done!
```

### Ask a Question
```
1. Go to "Chat" tab
2. Type: "What is the main topic?"
3. Click "Ask Question"
4. Get answer with sources
```

### Save Your Knowledge Base
```
1. Go to "Advanced" tab
2. Set database path: "./vector_db/my_docs"
3. Click "Save DB"
4. Use later by "Load DB"
```

---

## 🆘 Common Issues

### ❌ "OPENAI_API_KEY not found"
**Fix:** Add key to `.env` file
```bash
echo "OPENAI_API_KEY=sk-your-key" > .env
```

### ❌ "ModuleNotFoundError"
**Fix:** Install requirements
```bash
pip install -r requirements.txt
```

### ❌ "No documents loaded"
**Fix:** Upload PDF or website first in "Upload & Learn" tab

### ❌ "Slow responses"
**Fix:** 
- Use `gpt-3.5-turbo` instead of `gpt-4`
- Reduce `top_k` from 5 to 3
- Reduce chunk size

### ❌ "API rate limit exceeded"
**Fix:** Wait 1 minute or upgrade OpenAI plan

---

## 💡 Pro Tips

✅ **Start small** - Test with 1-2 page PDF  
✅ **Save DB** - Reuse vector DB to avoid reprocessing  
✅ **Be specific** - More detailed questions = better answers  
✅ **Check sources** - Always verify cited sources  
✅ **Monitor costs** - Track API usage  
✅ **Use correct URLs** - Website must be accessible  

---

## 🌐 Next Steps

### 1. Explore Features
- [ ] Upload multiple PDFs
- [ ] Load a website
- [ ] Save vector DB
- [ ] Review conversation history

### 2. Customize
- [ ] Adjust chunk settings
- [ ] Try different models
- [ ] Explore advanced features
- [ ] Look at source code

### 3. Deploy (Optional)
- [ ] Push to GitHub
- [ ] Deploy to Streamlit Cloud (free!)
- [ ] Share with others
- See `DEPLOYMENT.md` for details

---

## 📞 Support

**Having issues?**
1. Check README.md for detailed documentation
2. Check examples.py for code samples
3. Read DEPLOYMENT.md for deployment help
4. Review error messages carefully

---

## 🎓 Learning Resources

- [LangChain Docs](https://python.langchain.com)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [FAISS Guide](https://faiss.ai)
- [Streamlit Docs](https://docs.streamlit.io)

---

## 🎉 You're Ready!

That's it! You now have a working AI chatbot.

**Enjoy exploring! 🚀**

---

**Questions?** Check the detailed README.md or examples.py
what is data science
