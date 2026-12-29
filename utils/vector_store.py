
import chromadb


# Create ChromaDB client
client = chromadb.PersistentClient(
    path="./chroma_db"
)


# Create or connect to collection
collection = client.get_or_create_collection(
    name="documind_documents"
)


def store_document_chunks(chunks, embeddings, document_id):
    """
    Store document chunks separately using a unique document ID.
    """

    ids = []
    documents = []
    metadatas = []

    for index, chunk in enumerate(chunks):

        ids.append(f"{document_id}_chunk_{index}")
        documents.append(chunk["text"])

        metadatas.append({
            "page": chunk["page"],
            "document_id": document_id
        })

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    return len(chunks)



def search_document(question_embedding, document_id, results_count=3):
    """
    Search only within the selected document.
    """

    # Count all records in the collection
    document_count = collection.count()

    if document_count == 0:
        return None

    # Search only the selected document
    results = collection.query(
        query_embeddings=[
            question_embedding.tolist()
        ],
        n_results=min(results_count, document_count),
        where={"document_id": document_id}
    )

    if not results["documents"] or not results["documents"][0]:
        return None

    return results

