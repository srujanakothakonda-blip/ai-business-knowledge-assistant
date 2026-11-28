import chromadb

client = chromadb.Client()

collection = client.get_or_create_collection(
    name="company_policies"
)

def store_chunks(chunks):
    for i, chunk in enumerate(chunks):
        collection.add(
            ids=[str(i)],
            documents=[chunk]
        )

def search_chunks(query):
    results = collection.query(
        query_texts=[query],
        n_results=2
    )

    return results