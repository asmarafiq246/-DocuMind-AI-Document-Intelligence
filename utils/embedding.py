from sentence_transformers import SentenceTransformer


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(text_chunks):
    """
    Convert document text chunks into numerical embeddings.
    """

    texts = [
        chunk["text"] for chunk in text_chunks
    ]

    embeddings = model.encode(texts)

    return embeddings
