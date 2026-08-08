import streamlit as st
import pandas as pd
import plotly.express as px
from report_generator import generate_report



from utils import (
    dataframe_to_csv,
    convert_to_text,
    generate_report_filename
)

from components.sidebar import show_sidebar

from components.header import show_header
from components.cards import dashboard_cards

# -----------------------------
# Import Project Modules
# -----------------------------
from data_loader import (
    load_reviews,
    validate_dataset,
    clean_reviews,
    dataset_statistics
)

from embed_reviews import (
    create_embeddings,
    embedding_dimension,
    total_embeddings
)

from vector_store import (
    store_reviews,
    total_reviews
)

from sentiment import (
    add_sentiment,
    sentiment_summary,
    sentiment_percentages,
    top_positive_reviews,
    top_negative_reviews
)

from report_generator import generate_report

from utils import (
    dataframe_to_csv,
    convert_to_text,
    generate_report_filename
)

# -----------------------------
# Streamlit Configuration
# -----------------------------
st.set_page_config(
    page_title="Voice of Customer Synthesizer",
    page_icon="🎯",
    layout="wide"
)
show_sidebar()

# -----------------------------
# Sidebar
# -----------------------------
# with st.sidebar:

#     st.title("🎯 Product Pulse AI")

#     st.markdown("---")

#     st.write("### Features")

#     st.write("✅ Upload CSV Reviews")
#     st.write("✅ Automatic Data Cleaning")
#     st.write("✅ AI Embeddings")
#     st.write("✅ ChromaDB Vector Store")
#     st.write("✅ Sentiment Analysis")
#     st.write("✅ AI Product Improvement Report")

#     st.markdown("---")

#     st.info(
#         "Built using\n\n"
#         "- Streamlit\n"
#         "- Gemini\n"
#         "- ChromaDB\n"
#         "- Sentence Transformers"
#     )

# -----------------------------
# Main Title
# -----------------------------
# st.title("🎯 Voice of Customer Synthesizer")

# st.write(
#     """
# ─────────────────────────────────────────────────────────────────────────

#                      🧠 ProductBrain 2.0

# AI-Powered Customer Intelligence Platform

# Analyze thousands of customer reviews using AI,
# discover trends, prioritize features, and generate
# product roadmaps automatically.

# ─────────────────────────────────────────────────────────────────────────

# ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
# │ Reviews     │ │ Positive %  │ │ Health      │ │ Top Issue   │
# │ 5,420       │ │ 72%         │ │ 84/100      │ │ Payment     │
# └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘
# """
# )

show_header()

# -----------------------------
# Upload CSV
# -----------------------------
uploaded_file = st.file_uploader(
    "📂 Upload Product Reviews CSV",
    type=["csv"]
)

# -----------------------------
# Stop if no file uploaded
# -----------------------------
if uploaded_file is None:

    st.warning("Please upload a CSV file to continue.")

    st.stop()

# -----------------------------
# Load Data
# -----------------------------
try:

    df = load_reviews(uploaded_file)

except Exception as e:

    st.error(f"Error loading CSV:\n\n{e}")

    st.stop()

# -----------------------------
# Validate Dataset
# -----------------------------
missing = validate_dataset(df)

if len(missing) > 0:

    st.error(f"Missing Columns:\n\n{missing}")

    st.stop()

# -----------------------------
# Clean Dataset
# -----------------------------
df = clean_reviews(df)

df = df.reset_index(drop=True)

# -----------------------------
# Add Sentiment
# -----------------------------
df = add_sentiment(df)

# -----------------------------
# Dataset Statistics
# -----------------------------
stats = dataset_statistics(df)
summary = sentiment_summary(df)

# st.success("Dataset Loaded Successfully!")

# st.subheader("📊 Dataset Statistics")

# col1, col2, col3, col4 = st.columns(4)

# col1.metric(
#     "Total Reviews",
#     stats["Total Reviews"]
# )

# col2.metric(
#     "Average Rating",
#     stats["Average Rating"]
# )

# col3.metric(
#     "Highest Rating",
#     stats["Highest Rating"]
# )

# col4.metric(
#     "Lowest Rating",
#     stats["Lowest Rating"]
# )

st.success("Dataset Loaded Successfully!")

dashboard_cards(stats, summary)

# -----------------------------
# Generate Embeddings
# -----------------------------
reviews = df["review"].tolist()

with st.spinner("Generating embeddings..."):

    embeddings = create_embeddings(reviews)

    st.write("DataFrame rows:", len(df))
    st.write("Embeddings:", len(embeddings))

# -----------------------------
# Store in ChromaDB
# -----------------------------
st.write(df.columns.tolist())
stored = store_reviews(
    df,
    embeddings
)

# -----------------------------
# Embedding Information
# -----------------------------
st.subheader("🧠 Embedding Information")

col5, col6, col7 = st.columns(3)

col5.metric(
    "Embedding Dimension",
    embedding_dimension()
)

col6.metric(
    "Embeddings Generated",
    total_embeddings(embeddings)
)

col7.metric(
    "Stored in ChromaDB",
    total_reviews()
)

st.success("Embeddings generated and stored successfully.")
# ==========================================================
# SENTIMENT ANALYSIS
# ==========================================================

st.markdown("---")

st.subheader("😊 Sentiment Analysis")

summary = sentiment_summary(df)

percentage = sentiment_percentages(df)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Positive",
    summary.get("Positive", 0)
)

col2.metric(
    "Neutral",
    summary.get("Neutral", 0)
)

col3.metric(
    "Negative",
    summary.get("Negative", 0)
)

# ==========================================================
# CHARTS
# ==========================================================

st.markdown("---")

st.subheader("📊 Visual Analytics")

chart1, chart2 = st.columns(2)

# -----------------------------
# Rating Distribution
# -----------------------------

rating_fig = px.histogram(
    df,
    x="rating",
    title="Rating Distribution",
    nbins=5
)

chart1.plotly_chart(
    rating_fig,
    use_container_width=True
)

# -----------------------------
# Sentiment Pie Chart
# -----------------------------

pie_fig = px.pie(
    values=summary.values,
    names=summary.index,
    title="Sentiment Distribution"
)

chart2.plotly_chart(
    pie_fig,
    use_container_width=True
)

# ==========================================================
# DATASET PREVIEW
# ==========================================================

st.markdown("---")

st.subheader("📄 Dataset Preview")

st.dataframe(
    df,
    use_container_width=True
)

# ==========================================================
# DOWNLOAD CLEAN DATASET
# ==========================================================

csv = dataframe_to_csv(df)

st.download_button(
    label="⬇ Download Clean Dataset",
    data=csv,
    file_name="clean_reviews.csv",
    mime="text/csv"
)

# ==========================================================
# TOP POSITIVE REVIEWS
# ==========================================================

st.markdown("---")

st.subheader("🌟 Top Positive Reviews")

positive_reviews = top_positive_reviews(df)

if len(positive_reviews) == 0:

    st.info("No positive reviews found.")

else:

    for _, row in positive_reviews.iterrows():

        with st.expander(f"Review ID : {row['review_id']}"):

            st.write("**Product:**", row["product"])

            st.write("**Rating:**", row["rating"])

            st.write(row["review"])

# ==========================================================
# TOP NEGATIVE REVIEWS
# ==========================================================

st.markdown("---")

st.subheader("⚠ Top Negative Reviews")

negative_reviews = top_negative_reviews(df)

if len(negative_reviews) == 0:

    st.info("No negative reviews found.")

else:

    for _, row in negative_reviews.iterrows():

        with st.expander(f"Review ID : {row['review_id']}"):

            st.write("**Product:**", row["product"])

            st.write("**Rating:**", row["rating"])

            st.write(row["review"])

# ==========================================================
# EMBEDDING PREVIEW
# ==========================================================

st.markdown("---")

st.subheader("🧠 Embedding Preview")

st.write("First 20 values of the first embedding")

st.code(
    embeddings[0][:20]
)

st.success("Analysis completed successfully!")
# ==========================================================
# AI PRODUCT IMPROVEMENT REPORT
# ==========================================================

st.markdown("---")
st.header("🤖 AI Product Improvement Report")

st.write(
    """
Ask a question about the uploaded reviews.
Examples:
- What improvements should be made?
- Why are customers unhappy?
- What features do customers like?
- What are the top complaints?
"""
)

query = st.text_input(
    "Enter your question",
    value="What improvements should be made?"
)

if st.button("🚀 Generate AI Report"):

    if query.strip() == "":
        st.warning("Please enter a question.")
        st.stop()

    with st.spinner("Searching similar reviews and generating report..."):

        try:

            report = generate_report(query)

            st.success("AI Report Generated Successfully!")

            st.subheader("📄 Generated Report")

            st.markdown(report)

            # -----------------------------
            # Download Button
            # -----------------------------

            report_bytes = convert_to_text(report)

            st.download_button(
                label="⬇ Download Report",
                data=report_bytes,
                file_name=generate_report_filename(),
                mime="text/plain"
            )

        except Exception as e:

            st.error(f"Error while generating report:\n\n{e}")

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.markdown(
    """
### 🎯 About this Project

**Voice of Customer Synthesizer**

This application uses:

- 📊 Streamlit
- 🤖 Google Gemini
- 🧠 Sentence Transformers
- 💾 ChromaDB
- 🔍 Retrieval-Augmented Generation (RAG)

The AI analyzes customer reviews and generates an evidence-backed
Product Improvement Report using only the retrieved reviews,
reducing hallucinations and improving reliability.
"""
)

st.caption("Developed for BCT Generative AI Project")