import chromadb

# Persistent database
client = chromadb.PersistentClient(path="chromadb")
print("Max batch size:", client.get_max_batch_size())

# Collection
collection = client.get_or_create_collection(
    name="reviews"
)


def store_reviews(df, embeddings):
    """
    Store all reviews in ChromaDB using batch upserts.
    """

    df = df.reset_index(drop=True)

    ids = []
    documents = []
    vectors = []
    metadatas = []

    for i, row in df.iterrows():

        ids.append(str(i))
        documents.append(str(row["review"]))

        # Convert numpy array -> Python list
        vectors.append(embeddings[i].tolist())

        metadatas.append({
            "review_id": str(row.get("review_id", i)),
            "product": str(row["product"]),
            "rating": float(row["rating"]),
            "sentiment": str(row.get("sentiment", "Unknown"))
        })

    # Use Chroma's supported batch size if available
    try:
        batch_size = client.get_max_batch_size()
    except AttributeError:
        batch_size = 5000

    # Insert in batches
    for start in range(0, len(ids), batch_size):
        end = min(start + batch_size, len(ids))

        collection.upsert(
            ids=ids[start:end],
            documents=documents[start:end],
            embeddings=vectors[start:end],
            metadatas=metadatas[start:end]
        )

    return len(ids)


def total_reviews():
    return collection.count()


def clear_database():
    data = collection.get()

    if len(data["ids"]) > 0:
        collection.delete(ids=data["ids"])


def get_collection():
    return collection