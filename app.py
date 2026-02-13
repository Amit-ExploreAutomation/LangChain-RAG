# ============================================================
#  Your First RAG App — 6 Simple Steps
# ============================================================
#  RAG = load a PDF, search it, and let AI answer from it.
# ============================================================

import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS

from chain_helper import build_qa_chain, ask

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# --- STEP 1: Load the PDF ---
# Put your PDF in this folder and name it "attention.pdf" or "sample.pdf"
pdf_file = "attention.pdf" if os.path.isfile("attention.pdf") else "sample.pdf"
if not os.path.isfile(pdf_file):
    print("Error: Add a PDF named 'attention.pdf' or 'sample.pdf' to this folder.")
    exit(1)
loader = PyPDFLoader(pdf_file)
pages = loader.load()

# --- STEP 2: Split into small chunks ---
# So we can search and send only relevant parts to the AI
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(pages)

# --- STEP 3: Turn text into numbers (embeddings) ---
# So we can find "similar" chunks when you ask a question
embeddings = OpenAIEmbeddings()

# --- STEP 4: Store chunks in a searchable database (FAISS) ---
vectorstore = FAISS.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever()

# --- STEP 5: Connect the retriever to an AI (OpenAI) ---
llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, temperature=0, model="gpt-3.5-turbo")
qa_chain = build_qa_chain(llm, retriever)

# --- STEP 6: Ask a question and print the answer ---
question = "What are the key takeaways from the document in 5 lines?"
answer = ask(qa_chain, question)
print(answer)
