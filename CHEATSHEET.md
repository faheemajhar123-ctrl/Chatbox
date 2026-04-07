# 🤖 RAG Chatbot - Visual Guide & Cheat Sheet

Quick reference for all features and commands.

---

## 🚀 Quick Commands

```bash
# Install
pip install -r requirements.txt

# Run app
streamlit run app.py

# Test installation
python test_installation.py

# Run examples
python examples.py

# Automated setup
python setup.py
```

---

## 📱 User Interface Walkthrough

### **Tab 1: Upload & Learn** 📤
```
┌─────────────────────────────────────┐
│ 📄 Load Your Knowledge Base         │
├─────────────────────────────────────┤
│                                     │
│ 📤 Upload PDF Files                 │
│ ┌─────────────────────────────────┐ │
│ │ Choose PDF file(s)              │ │
│ │ [Upload Interface]              │ │
│ └─────────────────────────────────┘ │
│ [📥 Process PDF(s)]                 │
│                                     │
│ 🌐 Load from Website                │
│ ┌─────────────────────────────────┐ │
│ │ https://example.com             │ │
│ └─────────────────────────────────┘ │
│ [🔗 Load Website]                   │
│                                     │
│ Status: ✅ Knowledge base loaded!   │
│ 📊 Total documents: 42              │
└─────────────────────────────────────┘
```

### **Tab 2: Chat** 💬
```
┌─────────────────────────────────────┐
│ 💬 Ask Your AI Assistant            │
├─────────────────────────────────────┤
│                                     │
│ Q1: What is RAG?                    │
│   A: RAG is Retrieval-Augmented...  │
│   [📎 Show Sources]                 │
│                                     │
│ Q2: How does it work?               │
│   A: It retrieves documents...      │
│   [📎 Show Sources]                 │
│                                     │
│ ─────────────────────────────────── │
│                                     │
│ ❓ Ask a Question                    │
│ ┌─────────────────────────────────┐ │
│ │ Type your question here...      │ │
│ │                                 │ │
│ └─────────────────────────────────┘ │
│ Number of sources: [1 ─── 10] 3     │
│                                     │
│ [🚀 Ask Question]                   │
└─────────────────────────────────────┘
```

### **Tab 3: Advanced** 🚀
```
┌─────────────────────────────────────┐
│ 🚀 Advanced Features                │
├─────────────────────────────────────┤
│                                     │
│ 💾 Save/Load Vector DB              │
│ Path: [./vector_db]                 │
│ [💾 Save DB] [📂 Load DB]            │
│                                     │
│ 🔍 Similarity Search                │
│ [https://example.com]               │
│ Results: 5                          │
│ [🔎 Search]                         │
│                                     │
│ 💭 Conversation Insights            │
│ 📈 Questions asked: 12              │
│ 🕐 Last question: 2 min ago         │
└─────────────────────────────────────┘
```

---

## ⚙️ Configuration Panel (Sidebar)

```
┌──────────────────────────────────┐
│ ⚙️ Configuration                  │
├──────────────────────────────────┤
│                                  │
│ 🔑 OpenAI API Key                │
│ [sk-••••••••••]                  │
│                                  │
│ 🧠 LLM Model                     │
│ ⦿ gpt-3.5-turbo                 │
│ ○ gpt-4                          │
│ ○ gpt-4-turbo-preview            │
│                                  │
│ 📊 Chunk Settings                │
│ Chunk Size: ▰▰▰▰▰▰◯ 500          │
│ Chunk Overlap: ▰▰▰◯▰▰ 50         │
│                                  │
│ ✅ RAG Pipeline Initialized!     │
│                                  │
│ [🗑️ Clear All Data]              │
└──────────────────────────────────┘
```

---

## 🧠 How RAG Works (Visual)

```
INPUT PDFs
    │
    ├─ [PDF 1] ──┐
    ├─ [PDF 2] ──┼─→ 📄 TEXT EXTRACTION
    └─ [PDF 3] ──┘

                    ↓

    ┌────────────────────────────────┐
    │ CHUNKING                       │
    │ ┌──────────────────────────┐   │
    │ │ Chunk 1 (500 tokens)    │   │
    │ │ "RAG is a technique..." │   │
    │ └──────────────────────────┘   │
    │ ┌──────────────────────────┐   │
    │ │ Chunk 2 (with overlap)  │   │
    │ │ "...technique that uses" │   │
    │ └──────────────────────────┘   │
    └────────────────────────────────┘

                    ↓

    ┌────────────────────────────────┐
    │ EMBEDDINGS (Vector Conversion) │
    │ Chunk → [1.2, -0.5, 2.1, ...] │
    │ (1536-dimensional vector)      │
    └────────────────────────────────┘

                    ↓

    ╔════════════════════════════════╗
    ║ VECTOR DATABASE (FAISS)        ║
    ║ ┌──────────────┐               ║
    ║ │ Chunk 1 Vec  │               ║
    ║ │ Chunk 2 Vec  │               ║
    ║ │ Chunk 3 Vec  │               ║
    ║ │ ...          │               ║
    ║ └──────────────┘               ║
    ╚════════════════════════════════╝

                    ↓

USER QUESTION: "What is RAG?"
                    │
                    ├─→ CONVERT TO VECTOR
                    │   "What is..." → [0.8, -0.2, 1.5, ...]
                    │
                    ├─→ SIMILARITY SEARCH
                    │   Find top-3 most similar chunks
                    │
                    ├─→ RETRIEVE CONTEXT
                    │   ┌────────────────────────┐
                    │   │ Top 1: "RAG is..."     │
                    │   │ Score: 0.95            │
                    │   ├────────────────────────┤
                    │   │ Top 2: "Uses vectors.."│
                    │   │ Score: 0.87            │
                    │   └────────────────────────┘
                    │
                    └─→ LLM + CONTEXT
                        ┌────────────────────────┐
                        │ Q: What is RAG?        │
                        │ Context: [Top chunks]  │
                        │ Model: GPT-3.5-turbo   │
                        └────────────────────────┘
                                    │
                                    ↓
                            GENERATE ANSWER

RESPONSE:
"RAG stands for Retrieval-Augmented Generation.
It improves LLM responses by retrieving relevant
documents first, then generating answers using
both context and language model knowledge."

SOURCES:
1. PDF 1 (Page 5)
2. PDF 2 (Page 3)
```

---

## 🔑 Code Snippets

### Basic Usage
```python
from rag_pipeline import RAGPipeline

# Initialize
rag = RAGPipeline(api_key="sk-...")

# Load PDF
docs = rag.load_pdf("document.pdf")
rag.create_vector_db(docs)

# Ask question
response = rag.query("What is the main topic?")
print(response["answer"])
print(response["sources"])
```

### Advanced Usage
```python
from advanced_features import ChatMemory, RoleBasedAI

# Memory
memory = ChatMemory()
memory.add_turn(question, answer, sources)
context = memory.get_context(num_turns=3)

# Roles
roles = RoleBasedAI.list_roles()
prompt = RoleBasedAI.get_system_prompt("HR_Assistant")
```

### Persistence
```python
# Save DB
rag.save_db("./vector_db/my_database")

# Load DB later
rag.load_db("./vector_db/my_database")
response = rag.query("Follow-up question")
```

---

## 📊 Architecture Diagram

```
┌─────────────────────────────────────────────────────┐
│                    USER INTERFACE                    │
│              (Streamlit - app.py)                   │
├─────────────────────────────────────────────────────┤
│                                                     │
│    Upload Tab      │    Chat Tab      │ Advanced    │
│  [Files/URLs]      │  [Questions]     │  [DB Mgmt]  │
│                                                     │
└─────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ↓                   ↓                   ↓
┌──────────────────┐ ┌──────────────┐ ┌─────────────┐
│  Text Loading    │ │   RAG Engine │ │  RAG Engine │
│  (PDFs/URLs)     │ │  (Pipeline)  │ │  (Pipeline) │
│  rag_pipeline.py │ │ rag_pipeline │ │  rag_pipeline
└──────────────────┘ └──────────────┘ └─────────────┘
        │                   │                   │
        ├───────────────────┼───────────────────┤
        │                   │                   │
        ↓                   ↓                   ↓
    ┌────────────────────────────────────────┐
    │     CORE COMPONENTS                    │
    ├────────────────────────────────────────┤
    │ • Text Splitting                       │
    │ • Embedding Generation (OpenAI)        │
    │ • Vector Storage (FAISS)               │
    │ • Semantic Search                      │
    │ • LLM Integration (GPT)                │
    │ • Advanced Features (Memory, Roles)    │
    └────────────────────────────────────────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            │
                ┌───────────┴───────────┐
                │                       │
                ↓                       ↓
        ┌──────────────┐        ┌──────────────┐
        │  Vector DB   │        │    OpenAI    │
        │   (FAISS)    │        │  API (GPT)   │
        └──────────────┘        └──────────────┘
                │                       │
                └───────────┬───────────┘
                            │
                            ↓
                    ┌──────────────────┐
                    │  FINAL RESPONSE  │
                    │ • Answer         │
                    │ • Sources        │
                    │ • Confidence     │
                    └──────────────────┘
                            │
                            ↓
                ┌────────────────────────┐
                │   USER INTERFACE       │
                │  (Display Results)     │
                └────────────────────────┘
```

---

## 📈 Performance Tips

| Goal | Action |
|------|--------|
| **Faster responses** | Use gpt-3.5-turbo, reduce top-k to 3 |
| **Better accuracy** | Increase chunk_overlap, use gpt-4 |
| **Lower costs** | Cache embeddings, batch queries |
| **More relevant** | Fine-tune chunk size for your content |
| **Handle large docs** | Use hybrid search, split into groups |

---

## 🎯 Feature Comparison

| Feature | Status | Notes |
|---------|--------|-------|
| PDF Loading | ✅ | Full support |
| Website Loading | ✅ | URL-based |
| Text Chunking | ✅ | Configurable |
| Vector Search | ✅ | FAISS (fast) |
| LLM Integration | ✅ | GPT-3.5/4 |
| Chat Memory | ✅ | Conversation history |
| Source Citation | ✅ | With page numbers |
| Multi-Document | ✅ | Unlimited docs |
| Role-Based AI | ✅ | 5 predefined roles |
| Hybrid Search | ✅ | Semantic + keyword |
| DB Persistence | ✅ | Save/load |
| UI Interface | ✅ | Streamlit |
| Deployment Ready | ✅ | Cloud/Docker |

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| API Key Error | Add to .env: `OPENAI_API_KEY=sk-...` |
| Module Not Found | `pip install -r requirements.txt` |
| No Documents Loaded | Upload PDF/URL in "Upload & Learn" tab |
| Slow Responses | Switch to gpt-3.5-turbo, reduce top-k |
| Vector DB Error | Delete `vector_db/` and rebuild |
| Port Already Used | Change port in config |

---

## 📚 File Reference

```
app.py
├── Streamlit interface
├── Tab 1: Document upload
├── Tab 2: Chat interface
└── Tab 3: Advanced features

rag_pipeline.py
├── RAGPipeline class
├── load_pdf()
├── load_website()
├── create_vector_db()
├── add_documents()
├── query()
└── save_db() / load_db()

advanced_features.py
├── ChatMemory class
├── HybridSearch class
├── RoleBasedAI class
├── SourceCitation class
└── DocumentManager class

requirements.txt
├── langchain
├── openai
├── faiss-cpu
├── streamlit
├── pypdf
├── beautifulsoup4
├── requests
└── python-dotenv
```

---

## 🎓 Learning Path

```
Beginner
├─ Read QUICKSTART.md
├─ Run app.py
├─ Upload a PDF
└─ Ask a question
    │
    ↓
Intermediate
├─ Read README.md
├─ Modify chunk settings
├─ Try different models
└─ Use advanced features
    │
    ↓
Advanced
├─ Study source code
├─ Customize roles
├─ Deploy to cloud
└─ Optimize performance
    │
    ↓
Expert
├─ Fine-tune embeddings
├─ Add authentication
├─ Scale infrastructure
└─ Production hardening
```

---

## 🚀 Deployment Checklist

- [ ] Test locally with `python test_installation.py`
- [ ] Configure `.env` with production API key
- [ ] Review security settings
- [ ] Save vector DB
- [ ] Push to GitHub
- [ ] Choose deployment platform
- [ ] Deploy application
- [ ] Test deployed version
- [ ] Set up monitoring
- [ ] Document for team

---

## 💡 Best Practices

✅ **DO:**
- Save vector DB after processing
- Use gpt-3.5-turbo for cost efficiency
- Keep chunk size 400-700 tokens
- Test with small PDFs first
- Monitor API costs monthly
- Cite sources in responses
- Maintain conversation history

❌ **DON'T:**
- Use gpt-4 for every query (expensive)
- Trust LLM without context (hallucinations)
- Upload sensitive data without review
- Process huge PDFs without splitting
- Skip testing before deployment
- Forget to set API key
- Ignore error messages

---

**Ready to build? Start with [QUICKSTART.md](QUICKSTART.md) →**

