from sentence_transformers import SentenceTransformer
import numpy as np

# Load the embedding model only once
# This model generates 384-dimensional embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(reviews):
    """
    Generate embeddings for a list of review texts.

    Parameters:
        reviews (list): List of review strings

    Returns:
        numpy.ndarray: Array of embedding vectors
    """

    if len(reviews) == 0:
        return np.array([])

    embeddings = model.encode(
        reviews,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings


def create_single_embedding(text):
    """
    Generate embedding for a single query or review.

    Parameters:
        text (str): Input text

    Returns:
        numpy.ndarray: Embedding vector
    """

    embedding = model.encode(
        text,
        convert_to_numpy=True
    )

    return embedding


def embedding_dimension():
    """
    Returns the size of each embedding vector.
    """

    return model.get_sentence_embedding_dimension()


def total_embeddings(embeddings):
    """
    Returns the number of generated embeddings.
    """

    return len(embeddings)


def preview_embedding(embeddings, index=0, values=10):
    """
    Returns the first few values of an embedding vector.

    Parameters:
        embeddings : numpy array
        index : embedding number
        values : number of values to display

    Returns:
        list
    """

    if len(embeddings) == 0:
        return []

    return embeddings[index][:values]