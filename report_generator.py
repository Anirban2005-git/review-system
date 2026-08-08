from config import model
from retriever import (
    retrieve_reviews,
    format_retrieved_reviews
)


def generate_report(user_query):
    """
    Generate AI Product Improvement Report.
    """

    retrieved = retrieve_reviews(
        user_query,
        top_k=8
    )

    evidence = format_retrieved_reviews(retrieved)

    prompt = f"""
You are a Product Manager AI.

Use ONLY the reviews provided below.

Do NOT make assumptions.

Every recommendation must cite the Review IDs.

-------------------------

Customer Reviews

{evidence}

-------------------------

Generate a Product Improvement Report.

The report should contain:

1. Executive Summary

2. Overall Customer Sentiment

3. Positive Features

4. Common Customer Complaints

5. Recommended Product Improvements

6. Priority
(High / Medium / Low)

7. Confidence Score
(0-100%)

8. Evidence

Mention Review IDs beside every recommendation.

Do not hallucinate.

Only use the provided reviews.
"""

    response = model.generate_content(prompt)

    return response.text