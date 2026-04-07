from rag_pipeline import RAGPipeline

print("🚀 Starting RAG Pipeline...")
rag = RAGPipeline(use_local=True, model="qwen2:0.5b")

print("📄 Loading PDF...")
docs = rag.load_pdf(r"C:\Users\ADMIN\Downloads\BlueBridge_Logical_Reasoning_Shortcuts.pdf")

print("💽 Creating Vector DB...")
rag.create_vector_db(docs)

question = "What are the logical reasoning shortcuts?"
print(f"❓ Asking question: '{question}'")
res = rag.query(question)

print("\n🤖 Answer:\n", res['answer'])
