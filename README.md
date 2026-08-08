# 🚀 Product Pulse AI

**Product Pulse AI** is an AI-powered Voice of the Customer (VoC) system that analyzes customer reviews and generates actionable product insights.

It uses **NLP, embeddings, vector search, sentiment analysis, and Generative AI** to identify customer complaints, positive feedback, and product improvement opportunities.

## ✨ Features

* 📂 Upload and validate customer review CSV files
* 🧹 Clean and preprocess review data
* 🧠 Generate semantic embeddings
* 🔎 Semantic search using ChromaDB
* 😊 Positive, negative, and neutral sentiment analysis
* 📊 Interactive Streamlit dashboard
* 🤖 AI-generated product insights and recommendations
* 📄 Evidence-backed product improvement reports

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **Pandas**
* **ChromaDB**
* **Sentence Transformers / Embeddings**
* **Generative AI**
* **Git & GitHub**

## 📁 Project Structure

```text
Product Pulse/
├── app.py
├── config.py
├── data_loader.py
├── embed_reviews.py
├── vector_store.py
├── retriever.py
├── sentiment.py
├── report_generator.py
├── utils.py
├── components/
├── styles/
├── reviews.csv
├── requirements.txt
└── README.md
```

## 📊 Dataset Format

The CSV should contain:

```text
review_id
product
review
rating
```

Example:

```text
1,Product A,"Excellent product",5
2,Product A,"Battery drains quickly",2
```

## ⚙️ Installation

```bash
git clone https://github.com/Anirban2005-git/review-system.git
cd review-system
pip install -r requirements.txt
```

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

Then run:

```bash
streamlit run app.py
```

## 🔐 Important

The following files are kept local and are **not uploaded to GitHub**:

```text
.env
chroma_db/
chromadb/
__pycache__/
```

This keeps API credentials and generated database files out of the repository.

## 🎯 Goal

**Turn customer reviews into actionable product decisions using AI.**

## 👨‍💻 Author

**Anirban Bagchi**

GitHub: https://github.com/Anirban2005-git
