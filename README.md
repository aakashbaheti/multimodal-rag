# 📚 Multimodal Enterprise RAG System

*A 72-Hour Technical Challenge Prototype*
**Supports text, images, audio, video, knowledge graph construction, hybrid search, and evaluation-first design**
**Bonus Features Included: scene detection, sentiment analysis, topic reranking, real-time query feedback**

---

## 🚀 Overview

This project implements a **modular, evaluation-first Multimodal Enterprise RAG System** supporting:

* **Multimodal ingestion:** PDF, text, images, audio, and video
* **Hybrid search:** Vector retrieval + keyword filtering + graph-aware hints
* **Structured extraction:** Entities + relationships
* **Knowledge graph construction:** Using NetworkX
* **Vector storage:** In-memory Qdrant
* **User interface:** Streamlit app for uploading files & querying
* **Eval-first design:** pytest tests for retrieval quality and latency

It is designed following enterprise-grade architecture principles: modular pipelines, testability, graceful fallbacks, and clear extensibility.
Challenge reference: *Multimodal Enterprise RAG – Leveraging Knowledge Graphs and Hybrid Search*.

---

## ✨ Bonus Features Implemented

### ✅ 1. Scene Detection (Video)

Video ingestion includes:

* Frame analysis every N frames
* Histogram-based scene boundary detection
* Automatic extraction of one representative frame per scene
* OCR over scene frames
* Per-scene metadata:

```json
{
  "scene_id": 3,
  "frame_index": 540,
  "time_seconds": 18.0
}
```

---

### ✅ 2. Sentiment Detection (Text + Audio)

* Audio files are transcribed with Whisper
* Text sentiment is computed using VADER
* Sentiment labels & scores stored in chunk metadata:

```json
"sentiment": "positive",
"sentiment_score": 0.42
```

---

### ✅ 3. Topic-Based Reranking

After vector search, results pass through a **topic similarity reranker**:

* TF–IDF vectorization of query + chunks
* Cosine similarity scoring
* Combined score:
  `new_score = 0.6 * vector + 0.4 * topic_similarity`

Produces more relevant, topic-coherent rankings.

---

### ✅ 4. Real-Time Query Feedback

The Streamlit UI provides suggestions **before running a query**, such as:

* “Try adding more detail”
* “Consider phrasing your query as a question”
* “Add specific entities like a person or organization”

This improves retrieval quality and user experience.

---

## 🧱 Architecture

```
                          ┌───────────────┐
                          │  File Upload   │
                          └──────┬────────┘
                                 │
       ┌─────────────── Ingestion Pipeline ────────────────┐
       │                                                    │
   PDF → OCR        Image → OCR      Audio → Whisper      Video → Scenes + OCR
       │                                                    │
       └───────────────────────┬────────────────────────────┘
                               ▼
                    Entity + Relationship Extraction
                               ▼
                     Knowledge Graph (NetworkX)
                               ▼
     Hybrid Search = Vector Search (Qdrant) 
                   + Keyword Score
                   + Topic Reranking
                               ▼
                      Answer Generation
                               ▼
                     Streamlit User Interface
```

---

## 🧪 Evaluation-First Design

Before building the pipeline, a set of **retrieval unit tests** was implemented:

### Tests included

* **Retrieval correctness:**
  Ensures known queries (“Who is John Smith?”) return the expected text.
* **HQ lookup correctness:**
  Ensures “Where is Acme Corp headquartered?” returns “Seattle”.
* **Latency test:**
  Guarantees the full pipeline responds in under 2 seconds.
* **Offline embeddings:**
  Deterministic local hashing → stable, testable, no API dependencies.

Run tests:

```bash
pytest -q
```

---

## 📥 Ingestion Capabilities

### Supported Modalities

| Modality         | Processing                                 |
| ---------------- | ------------------------------------------ |
| **PDF**          | PyMuPDF text extraction                    |
| **Images**       | Tesseract OCR                              |
| **Audio (.mp3)** | Whisper transcription + sentiment analysis |
| **Video (.mp4)** | Scene detection + OCR per scene            |

Each ingestion step outputs:

```json
{
  "text": "...",
  "metadata": {
    "modality": "video",
    "source_file": "...",
    "scene_id": 1,
    "time_seconds": 12.5
  }
}
```

---

## 🧬 Entity & Relationship Extraction

A deterministic offline extractor identifies:

* Named entities (People, Organizations, etc.)
* Simple sequential relationships (e.g., “related_to”)

Ensures fully offline, testable extraction needed for evaluation.

---

## 🌐 Knowledge Graph

Built using **NetworkX MultiDiGraph**:

* Nodes = entities
* Edges = relationships
* Metadata = modality, source, timestamps, sentiment, scene id

The graph can later support:

* Subgraph reasoning
* Multi-hop traversal
* Context reassembly

---

## 🧠 Vector Storage & Hybrid Search

### Vector DB:

* In-memory Qdrant collection
* Offline hash-based embeddings for deterministic behavior

### Hybrid Search Pipeline:

1. **Query triage** (lookup / summarization / linkage)
2. **Vector search**
3. **Keyword matching**
4. **Topic-based reranking (TF–IDF)**
5. **Answer generation**

---

## 🔐 (Optional) Security-Aware Design Framework

(If restrictions added later)

* Query length limits
* Banned keyword detection (e.g., “password”, “SSN”)
* Role-based request placeholders
* Graceful error return instead of exception

---

## 🖥 User Interface (Streamlit)

The Streamlit UI supports:

* Uploading PDFs, images, audio, or videos
* Automatic ingestion & vector insertion
* Query input with real-time improvement suggestions
* Display of:

  * Scores
  * Text
  * Sentiment
  * Metadata (scene id, timestamps, etc.)

Run UI:

```bash
streamlit run ui/app.py
```

---

## 📂 Project Structure

```
multimodal-rag/
│
├── ingestion/
│   ├── pdf_ingest.py
│   ├── image_ingest.py
│   ├── audio_ingest.py
│   ├── video_ingest.py
│
├── preprocess/
│   ├── ocr.py
│   ├── whisper_transcribe.py
│   ├── scene_detection.py
│   ├── sentiment.py
│
├── extraction/
│   ├── entity_extractor.py
│
├── graph/
│   ├── graph_builder.py
│   ├── graph_query.py
│
├── vector/
│   ├── embed.py          # offline hash embeddings
│   ├── qdrant_client.py
│
├── hybrid_search/
│   ├── triage.py
│   ├── keyword.py
│   ├── topic_rerank.py
│   ├── pipeline.py
│   ├── query_feedback.py
│
├── ui/
│   ├── app.py
│
├── tests/
│   ├── conftest.py
│   ├── test_eval_basic.py
│   ├── test_entity_extractor.py
│
├── README.md
└── requirements.txt
```

---

## ▶️ Quick Start

### 1. Create venv & install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run tests

```bash
pytest -q
```

### 3. Launch UI

```bash
streamlit run ui/app.py
```

---

## 🎯 Final Notes

This prototype demonstrates:

* Enterprise-level modularity
* Multimodal ingestion
* Hybrid retrieval
* Evaluation-first engineering
* Extensibility through bonus features
* Deterministic offline operation for testing


