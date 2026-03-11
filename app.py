import streamlit as st

from scripts.extract_text import load_documents
from scripts.preprocess import preprocess_documents
from scripts.embeddings import create_embeddings
from scripts.search_engine import SemanticSearch


# Page config
st.set_page_config(
    page_title="Academic Semantic Search Engine",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Academic Semantic Search Engine")
st.write("Search research papers using semantic meaning")


# Load documents
documents = load_documents("dataset")

# Preprocess
clean_docs = preprocess_documents(documents)

# Extract text
texts = [doc["text"] for doc in clean_docs]

# Create embeddings
embeddings = create_embeddings(texts)

# Initialize search
search_engine = SemanticSearch(embeddings, clean_docs)


# Search box
query = st.text_input("🔎 Enter your research query")


if query:

    results = search_engine.search(query)

    st.subheader("Top Results")

    for r in results:

        st.markdown(f"### 📄 {r['name']}")

        st.write(r["text"][:200] + "...")

        pdf_path = r["path"]

        # Open PDF button
        st.link_button(
            "📖 Open Full Research Paper",
            pdf_path
        )

        # Download option
        with open(pdf_path, "rb") as f:
            st.download_button(
                label="⬇ Download PDF",
                data=f,
                file_name=r["name"],
                mime="application/pdf"
            )

        st.divider()