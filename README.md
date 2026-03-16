# Socio-Environmental Conflict Research Copilot 🌿

An AI-powered assistant that helps researchers navigate, question, and synthesize academic literature on socio-environmental conflicts, with a sharp focus on Latin America.

---

## 🚀 Features

- **💬 Interactive Chat**: Ask complex questions across 20 academic papers. Grounded answers with APA citations.
- **📄 Paper Browser**: Filter and search through the catalog of metadata, abstracts, and identifiers.
- **📊 Analytics Dashboard**: Visualize the collection by year, journal, and geographic study area.
- **🎯 4 Prompt Strategies**: Compare Delimiters, JSON Output, Few-Shot, and Chain-of-Thought reasoning.
- **🗺 Geographic Insights**: Interactive maps showing where journals are published and which territories are studied.

---

## 🏗 System Architecture

The system implements a classic **Retrieval-Augmented Generation (RAG)** pipeline.

```mermaid
graph TD
    A[20 Academic PDFs] --> B[Ingestion Pipeline]
    B --> C[Text Cleaning & Metadata]
    C --> D[Token Chunking]
    D --> E[OpenAI Embeddings]
    E --> F[(ChromaDB)]
    
    G[User Query] --> H[Retriever]
    H --> I[Similarity Search]
    I --> F
    F --> J[Top-k Context]
    J --> K[GPT-4 Generator]
    K --> L[Cited Academic Response]
```

### Component Breakdown
- **Ingestion**: Uses `PyMuPDF` for fast extraction and `regex` for cleaning.
- **Chunking**: `TokenChunker` with size 512 and overlap 50.
- **Vector Store**: `ChromaDB` for persistent local storage.
- **LLM**: Powered by `gpt-4o-mini` for reasoning and response generation.

---

## 🛠 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/GeraldyAle16/Socio-Environmental-Conflict-Research-Copilot.git
   cd Socio-Environmental-Conflict-Research-Copilot
   ```

2. **Setup environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure API Key**:
   Create a `.env` file and add your key:
   ```bash
   OPENAI_API_KEY=sk-your-key-here
   ```

4. **Run Ingestion**:
   ```bash
   python -m src.ingest
   ```

5. **Launch App**:
   ```bash
   streamlit run app/main.py
   ```

---

## 🧪 Technical Details

### Chunking Configurations
| Configuration | Chunk Size | Overlap | Use Case |
| :--- | :--- | :--- | :--- |
| Balanced | 512 tokens | 50 tokens | Default for general Q&A |
| Precise | 256 tokens | 25 tokens | Better for factual retrieval |

### Prompt Strategies Comparison
| Strategy | Best For | Token Usage | Accuracy |
| :--- | :--- | :--- | :--- |
| **V1: Delimiters** | Simple factual Q&A | Low | High |
| **V2: JSON** | Structured data/API | Medium | High |
| **V3: Few-shot** | Style consistency | High | Very High |
| **V4: CoT** | Complex synthesis | High | Superior |

---

## ⚠️ Limitations

1. **Table Extraction**: Complex tables are linearized, which may lose some structural context.
2. **Local Vector Store**: Uses `ChromaDB` locally; for production scale, a cloud-native vector DB would be preferred.
3. **Scanned PDFs**: The system assumes text-layers are present; OCR is not currently implemented.

---

## 👤 Author

**Geraldy Alejandra Rojas**
*Socio-Environmental Conflict Research Copilot*
Course: AI Systems Project
Date: March 2026

---

## 🔬 Prompt Engineering Analysis

| Strategy | Performance | Reasoning Level | Token Efficiency |
| :--- | :--- | :--- | :--- |
| **V1: Delimiters** | Excellent for extraction | Low | High |
| **V2: JSON** | Required for structured tasks | Low | Medium |
| **V3: Few-Shot**| Best for citation accuracy | High | Low |
| **V4: CoT** | Superior for synthesis | Very High | Low |

### Insights from Deployment
1. **Consistency**: Few-shot (V3) significantly reduces hallucinations when citing specifically from the provided chunks.
2. **Logic**: Chain-of-Thought (V4) is best for synthesizing multiple papers to answer "How" or "Why" questions, but adds latency.
3. **Structured Data**: JSON output (V2) is critical when the assistant needs to power auxiliary UI components (e.g., list of key actors).