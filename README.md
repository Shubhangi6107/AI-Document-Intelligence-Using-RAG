**📚 AI-Powered Document Intelligence & Question Answering using RAG**

A **Retrieval-Augmented Generation (RAG)** based Question Answering system that allows users to ask natural-language questions from a collection of PDF documents.

The system combines **semantic search, vector embeddings, FAISS, Cross-Encoder re-ranking, and a lightweight Hugging Face language model (FLAN-T5)** to retrieve the most relevant information from documents and generate answers grounded in the retrieved context.

**🎯 Objective**

The objective of this project is to build an efficient **document-based Question Answering system** that can:

- Read and process multiple PDF documents
- Split large documents into meaningful text chunks
- Convert text into semantic embeddings
- Store embeddings in a FAISS vector database
- Retrieve relevant document sections based on user questions
- Re-rank retrieved results using a Cross-Encoder
- Generate answers using a lightweight language model
- Provide the source pages used to answer the question

The system is designed to reduce dependence on keyword-based search and provide **context-aware answers from unstructured PDF data**.


**🔄 End-to-End Workflow**

**1\. PDF Document Loading**

The system scans the Sample PDFs folder and loads all available PDF files using **PyPDFLoader**.

Multiple PDF documents can be processed together, making the system suitable for creating a small document knowledge base.

**2\. Text Extraction**

Text is extracted from each PDF along with useful metadata such as:

- Page number
- Source document information

The metadata is retained throughout the RAG pipeline so that the system can identify the source page of retrieved information.

**3\. Document Chunking**

Large documents are divided into smaller text chunks using **RecursiveCharacterTextSplitter**.

Chunking makes large documents easier to search semantically and helps provide focused context to the language model.

**4\. Semantic Embeddings**

Each document chunk is converted into a numerical vector using:

sentence-transformers/all-MiniLM-L6-v2

Unlike traditional keyword matching, embeddings capture the **semantic meaning** of text.

This allows the system to identify relevant content even when the question and document use different words but express a similar concept.

**5\. FAISS Vector Database**

The generated embeddings are stored in a **FAISS vector database**.

FAISS enables efficient similarity search over document embeddings.

The system initially retrieves the **Top 10 most semantically similar chunks** for each user query.

**🔍 Semantic Retrieval**

When a user asks a question, the retrieval process follows:

User Question

↓

Question Embedding

↓

FAISS Similarity Search

↓

Top 10 Relevant Chunks

The first retrieval stage focuses on **high recall**, ensuring that potentially relevant information is not missed.

**🎯 Cross-Encoder Re-ranking**

One of the key features of this project is the use of a **Cross-Encoder re-ranking stage**.

After FAISS retrieves the Top 10 candidate chunks, the system applies:

cross-encoder/ms-marco-MiniLM-L-6-v2

The Cross-Encoder evaluates each:

Question + Retrieved Document

pair and assigns a relevance score.

The documents are then sorted according to their relevance scores.

Finally, only the **Top 3 most relevant chunks** are selected for answer generation.

**Two-Stage Retrieval Strategy**

FAISS

↓

Top 10 Candidates

↓

Cross-Encoder

↓

Relevance Scoring

↓

Re-ranking

↓

Top 3 Relevant Documents

This approach helps improve the quality of the context provided to the language model.

**🧠 Context Construction**

The final Top 3 chunks are combined to create the context supplied to the language model.

This helps keep the generated response grounded in the retrieved documents.

**🤖 Answer Generation**

The project uses:

**Google FLAN-T5 Small**

through the Hugging Face Transformers pipeline.

**📄 Source Attribution**

Along with the generated answer, the system displays the retrieved source information, including:

- Source page number
- Retrieved document content
- Cross-Encoder relevance score

This provides transparency into **where the answer came from**.

**⭐ Why This Project Stands Out**

A basic RAG project generally follows:

PDF → Embeddings → Vector Search → LLM → Answer

This project goes one step further by introducing a **Cross-Encoder re-ranking stage**:

PDF

↓

Chunking

↓

Embeddings

↓

FAISS

↓

Top 10 Retrieval

↓

Cross-Encoder Re-ranking

↓

Top 3 Relevant Chunks

↓

FLAN-T5

↓

Grounded Answer

↓

Source Pages

The Cross-Encoder acts as an additional relevance filter between retrieval and generation.

Therefore, the project demonstrates more than basic LLM integration. It showcases an understanding of the **complete RAG retrieval pipeline and retrieval quality optimization**.

**💡 Key Features**

**🔹 Multi-PDF Knowledge Base**

The system can process multiple PDFs placed inside the input folder.

**🔹 Semantic Search**

Uses sentence embeddings instead of simple keyword matching.

**🔹 Vector Database**

FAISS provides efficient similarity-based retrieval.

**🔹 Two-Stage Retrieval**

The system combines:

1. Vector similarity search
2. Cross-Encoder re-ranking

**🔹 Lightweight Local LLM**

FLAN-T5 Small is used instead of a paid external API.

This makes the project suitable for experimentation on systems with limited computational resources.

**🔹 Source-Aware Answers**

The system provides the pages and retrieved document sections used for generating the answer.

**🔹 Interactive Question Answering**

Users can continuously ask questions through an interactive command-line interface.

The session can be terminated using:

exit

**🛠️ Technologies Used**

| **Technology**        | **Purpose**                    |
| --------------------- | ------------------------------ |
| Python                | Core development               |
| PyPDF                 | PDF processing                 |
| LangChain             | RAG orchestration              |
| Hugging Face          | Embeddings and LLM integration |
| Sentence Transformers | Semantic embeddings            |
| FAISS                 | Vector similarity search       |
| Cross-Encoder         | Document re-ranking            |
| FLAN-T5               | Answer generation              |
| Transformers          | Local NLP model pipeline       |

**📦 Main Libraries**

pypdf

faiss-cpu

sentence-transformers

transformers

accelerate

langchain

langchain-community

langchain-core

langchain-huggingface

**📊 Retrieval Transparency**

The project does not simply return an answer.

It also exposes the retrieval process by displaying:

Rank

Page

Cross Encoder Score

Retrieved Content

This makes it easier to inspect whether the retrieved documents are actually relevant to the user's question.

**✅ Advantages**

- Works with multiple PDF documents
- Uses semantic rather than keyword-based retrieval
- Efficient vector search using FAISS
- Improves retrieval through Cross-Encoder re-ranking
- Uses a lightweight language model
- Does not require a paid LLM API
- Provides source page information
- Supports continuous interactive questioning
- Uses a modular RAG architecture
- Easy to extend with additional PDF documents

**🚀 Future Improvements**

The project can be further enhanced by adding:

- Streamlit-based web interface
- Persistent FAISS index
- Conversational memory
- Chat history
- Hybrid keyword + semantic retrieval
- Advanced re-ranking models
- Larger open-source LLMs
- PDF upload functionality
- OCR support for scanned documents
- Answer confidence scoring
  
**🔐 API & Cost**

This project is designed around **open-source/local models** and does not depend on a paid external LLM API.

**Models Used**

**Embedding Model**

sentence-transformers/all-MiniLM-L6-v2

**Re-ranking Model**

cross-encoder/ms-marco-MiniLM-L-6-v2

**Generation Model**

google/flan-t5-small

This makes the project useful for learning and experimentation without requiring paid API credentials.

**🌟 Project Highlights**

**Multi-stage RAG pipeline combining FAISS retrieval with Cross-Encoder re-ranking and local FLAN-T5 generation.**

**Highlights**

- 📚 Multi-PDF knowledge base
- 🔎 Semantic retrieval
- 🗂️ FAISS vector database
- 🎯 Cross-Encoder re-ranking
- 🤖 Local FLAN-T5 model
- 📄 Source page tracking
- 💻 Interactive Question Answering
- 💰 No paid LLM API required
- ⚡ Lightweight architecture

Instead of directly asking an LLM to generate an answer, the system first searches the document knowledge base, identifies relevant information, re-ranks the retrieved content, and then generates an answer using the selected context.

The combination of **semantic retrieval + Cross-Encoder re-ranking + grounded generation + source attribution** makes this a practical example of an end-to-end RAG pipeline.
