from document_loader import load_document
from text_chunker import chunk_text
from vector_store import store_chunks, search_chunks
from llm_service import ask_llm

# Load document
text = load_document("documents/company_policy.txt")

# Chunk document
chunks = chunk_text(text)

# Store chunks
store_chunks(chunks)

# Ask question
question = input("Ask a question: ")

# Retrieve relevant chunks
results = search_chunks(question)

context = "\n".join(results["documents"][0])

# Generate answer
answer = ask_llm(context, question)

print("\nAnswer:")
print(answer)