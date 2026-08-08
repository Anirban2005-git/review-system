import streamlit as st

def dashboard_cards(stats, summary):

    total_reviews = stats["Total Reviews"]

    positive = summary.get("Positive", 0)

    negative = summary.get("Negative", 0)

    positive_percent = round(
        (positive / total_reviews) * 100,
        1
    ) if total_reviews else 0

    health_score = max(0, min(100, int(positive_percent)))

    top_issue = "Payment"

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "📋 Total Reviews",
        total_reviews
    )

    c2.metric(
        "😊 Positive",
        f"{positive_percent}%"
    )

    c3.metric(
        "💚 Product Health",
        f"{health_score}/100"
    )

    c4.metric(
        "⚠ Top Issue",
        top_issue
    )