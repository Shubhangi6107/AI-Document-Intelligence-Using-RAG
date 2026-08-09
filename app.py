import os
import streamlit as st

from transformers import pipeline
from sentence_transformers import CrossEncoder

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter


st.set_page_config(page_title="RAG PDF Chatbot")

st.title("📄 RAG PDF Chatbot")

st.write("Ask Questions from Multiple PDFs")


@st.cache_resource
def load_models():

    # ------------------------
    # Load PDFs
    # ------------------------

    folder = "Sample PDFs"

    documents = []

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            loader = PyPDFLoader(os.path.join(folder, file))

            documents.extend(loader.load())

    # ------------------------
    # Split Documents
    # ------------------------

    splitter = RecursiveCharacterTextSplitter(

        chunk_size=500,

        chunk_overlap=50

    )

    chunks = splitter.split_documents(documents)

    # ------------------------
    # Embedding Model
    # ------------------------

    embedding_model = HuggingFaceEmbeddings(

        model_name="sentence-transformers/all-MiniLM-L6-v2"

    )

    # ------------------------
    # Cross Encoder
    # ------------------------

    reranker = CrossEncoder(

        "cross-encoder/ms-marco-MiniLM-L-6-v2"

    )

    # ------------------------
    # Vector DB
    # ------------------------

    vector_db = FAISS.from_documents(

        chunks,

        embedding_model

    )

    # ------------------------
    # FLAN T5
    # ------------------------

    pipe = pipeline(

        task="text2text-generation",

        model="google/flan-t5-small",

        max_new_tokens=200,

        temperature=0

    )

    return vector_db, reranker, pipe


vector_db, reranker, pipe = load_models()


query = st.text_input("Ask Question")


if st.button("Get Answer"):

    docs = vector_db.similarity_search(query, k=10)

    pairs = []

    for doc in docs:

        pairs.append([query, doc.page_content])

    scores = reranker.predict(pairs)

    reranked_docs = sorted(

        zip(docs, scores),

        key=lambda x: x[1],

        reverse=True

    )

    final_docs = []

    for doc, score in reranked_docs[:3]:

        final_docs.append(doc)

    context = ""

    for doc in final_docs:

        context += doc.page_content + "\n\n"

    prompt = f"""
You are a helpful assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, reply:
I could not find the answer in the provided documents.

Context:
{context}

Question:
{query}

Answer:
"""

    answer = pipe(prompt)[0]["generated_text"]

    st.subheader("Answer")

    st.write(answer)

    st.subheader("Retrieved Documents")

    for i, (doc, score) in enumerate(reranked_docs[:3], start=1):

        st.write(f"Rank : {i}")

        st.write(f"Page : {doc.metadata['page']+1}")

        st.write(f"Cross Encoder Score : {round(float(score),4)}")

        st.divider()

    st.subheader("Source Text")

    for doc in final_docs:

        st.write(f"Page : {doc.metadata['page']+1}")

        st.write(doc.page_content[:400])

        st.divider()