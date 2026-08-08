# import streamlit as st
# import os

# print("Loaded sidebar from:", os.path.abspath(__file__))


# def show_sidebar():
#     """Render the application sidebar."""

#     with st.sidebar:
#         # -------------------------------
#         # Logo & Branding
#         # -------------------------------
#         st.image(
#             "https://img.icons8.com/fluency/96/artificial-intelligence.png",
#             width=80,
#         )

#         st.title("ProductBrain 2.0")
#         st.caption("AI-Powered Product Intelligence Platform")

#         st.divider()

#         # -------------------------------
#         # Navigation
#         # -------------------------------
#         st.markdown("### 🧭 Navigation")

#         pages = {
#             "🏠 Dashboard": "dashboard",
#             "📤 Upload Data": "upload",
#             "⭐ Customer Reviews": "reviews",
#             "🧠 AI Insights": "insights",
#             "📈 Trends": "trends",
#             "🛣 Product Roadmap": "roadmap",
#             "💬 AI Chat": "chat",
#             "📄 Reports": "reports",
#             "⚙ Settings": "settings",
#         }

#         # Default page
#         if "page" not in st.session_state:
#             st.session_state.page = "dashboard"

#         # Navigation Buttons
#         for label, page in pages.items():
#             if st.button(label, use_container_width=True):
#                 st.session_state.page = page

#         st.divider()

#         # -------------------------------
#         # AI Pipeline
#         # -------------------------------
#         st.markdown("### ⚡ AI Pipeline")

#         st.success("✔ Data Cleaning")
#         st.success("✔ Sentiment Analysis")
#         st.success("✔ Embedding Generation")
#         st.success("✔ ChromaDB Storage")
#         st.success("✔ Retrieval (RAG)")
#         st.success("✔ AI Recommendation Engine")

#         st.divider()

#         # -------------------------------
#         # System Status
#         # -------------------------------
#         st.markdown("### 📡 System Status")

#         col1, col2 = st.columns(2)

#         with col1:
#             st.metric("Version", "2.0")

#         with col2:
#             st.metric("Status", "🟢 Online")

#         st.divider()

#         # -------------------------------
#         # Tech Stack
#         # -------------------------------
#         with st.expander("🛠 Tech Stack"):
#             st.write("• Streamlit")
#             st.write("• Google Gemini")
#             st.write("• ChromaDB")
#             st.write("• Sentence Transformers")
#             st.write("• Plotly")
#             st.write("• Pandas")

#         st.divider()

#         st.caption("© 2026 ProductBrain AI")

import streamlit as st

def show_sidebar():
    with st.sidebar:
        st.image(
            "https://img.icons8.com/fluency/96/artificial-intelligence.png",
            width=80
        )

        st.title("ProductBrain 2.0")
        st.caption("AI-Powered Product Intelligence Platform")

        st.divider()

        st.markdown("### 🧭 Navigation")

        st.button("🏠 Dashboard", use_container_width=True)
        st.button("📤 Upload Data", use_container_width=True)
        st.button("⭐ Customer Reviews", use_container_width=True)
        st.button("🧠 AI Insights", use_container_width=True)
        st.button("📈 Trends", use_container_width=True)
        st.button("🛣 Product Roadmap", use_container_width=True)
        st.button("💬 AI Chat", use_container_width=True)
        st.button("📄 Reports", use_container_width=True)
        st.button("⚙ Settings", use_container_width=True)

        st.divider()

        st.markdown("### ⚡ AI Pipeline")
        st.success("✔ Data Cleaning")
        st.success("✔ Sentiment Analysis")
        st.success("✔ Embedding Generation")
        st.success("✔ ChromaDB Storage")
        st.success("✔ Retrieval (RAG)")
        st.success("✔ AI Recommendation Engine")

        st.divider()

        st.caption("© 2026 ProductBrain AI")