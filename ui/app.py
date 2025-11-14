import streamlit as st
import sys
import os

# Make repo root importable
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ingestion.image_ingest import ingest_image
from ingestion.pdf_ingest import ingest_pdf
from ingestion.audio_ingest import ingest_audio
from ingestion.video_ingest import ingest_video
from vector.qdrant_client import init_collection, add_documents
from hybrid_search.pipeline import answer_query
from hybrid_search.query_feedback import get_query_feedback

# Initialize vector collection once per session
if "initialized" not in st.session_state:
    init_collection()
    st.session_state["initialized"] = True

st.title("Multimodal Enterprise RAG Demo")

# -------------------------
# File upload + ingestion
# -------------------------

uploaded_file = st.file_uploader(
    "Upload a file",
    type=["pdf", "png", "jpg", "jpeg", "mp3", "mp4", "mpeg4"],
)

docs = None  # will hold ingested documents for this upload

if uploaded_file is not None:
    # Save uploaded file to a temporary path in the working directory
    temp_path = os.path.join("uploaded_temp_" + uploaded_file.name)
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    # Determine file type based on extension
    ext = uploaded_file.name.lower().split(".")[-1]

    # PDF
    if ext == "pdf":
        st.write("Processing PDF...")
        docs = ingest_pdf(temp_path)

    # Images
    elif ext in ["png", "jpg", "jpeg"]:
        st.write("Processing image (OCR)...")
        docs = ingest_image(temp_path)

    # Audio
    elif ext == "mp3":
        st.write("Processing audio (transcription + sentiment)...")
        docs = ingest_audio(temp_path)

    # Video
    elif ext in ["mp4", "mpeg4"]:
        st.write("Processing video (scene detection + OCR)...")
        docs = ingest_video(temp_path)
        if not docs:
            st.warning("No usable scenes detected in video.")

    else:
        st.error("Unsupported file type.")

    # If we got any docs back, add them to the vector store
    if docs:
        add_documents(docs)
        st.success(f"Ingested {len(docs)} chunks from {ext.upper()} file.")

st.markdown("---")

# -------------------------
# Query + results
# -------------------------

query = st.text_input("Ask a question")

run_clicked = st.button("Run search")

if query and run_clicked:
    # Optional: real-time feedback on query quality
    feedback = get_query_feedback(query)
    if feedback:
        st.info("Tips to improve your query:")
        for tip in feedback:
            st.write(f"- {tip}")

    # Run hybrid search pipeline
    results = answer_query(query)

    if not results:
        st.warning("No results found.")
    else:
        st.subheader("Top results")
        for r in results[:5]:
            score = r.get("score", 0.0)
            text = r.get("text", "")
            md = r.get("metadata", {}) or {}

            st.markdown(f"**Score:** {score:.3f}")
            st.write(text)

            # Show a bit of metadata if present
            modality = md.get("modality")
            if modality:
                st.write(f"Modality: {modality}")

            if "sentiment" in md:
                st.write(
                    f"Sentiment: {md['sentiment']} "
                    f"({md.get('sentiment_score', 0):.2f})"
                )

            if "scene_id" in md:
                st.write(
                    f"Scene ID: {md['scene_id']}, "
                    f"time: {md.get('time_seconds', 0):.1f}s"
                )

            st.write("---")
