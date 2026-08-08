from vector_store import get_collection
from embed_reviews import create_single_embedding


def retrieve_reviews(query, top_k=5):
    """
    Retrieve the most relevant reviews using semantic search.

    Parameters:
        query (str): User query
        top_k (int): Number of reviews to retrieve

    Returns:
        dict
    """

    collection = get_collection()

    query_embedding = create_single_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=top_k
    )

    return results


def format_retrieved_reviews(results):
    """
    Format retrieved reviews for Gemini.
    """

    formatted_text = ""

    if len(results["documents"]) == 0:
        return "No reviews found."

    documents = results["documents"][0]
    ids = results["ids"][0]
    metadata = results["metadatas"][0]

    for i in range(len(documents)):

        formatted_text += (
            f"Review ID: {ids[i]}\n"
            f"Rating: {metadata[i]['rating']}\n"
            f"Product: {metadata[i]['product']}\n"
            f"Review: {documents[i]}\n\n"
        )

    return formatted_text


def print_results(results):
    """
    Print retrieved reviews in terminal (optional).
    """

    docs = results["documents"][0]
    ids = results["ids"][0]

    for i in range(len(docs)):
        print("=" * 60)
        print("Review ID:", ids[i])
        print(docs[i])