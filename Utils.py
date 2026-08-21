from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from pypdf import PdfReader
#RAG 1: Extract text from PDF
def extract_pdf(file):
    reader = PdfReader(file)
    text = "" 
    for page in reader.pages:
        text += page.extract_text()
    return text 

#RAG 2:splitting text
def split_text(text):
    splitter = RecursiveCharacterTextSplitter( chunk_size = 300, chunk_overlap = 50)
    return splitter.split_text(text)

#RAG 3: Create embeddings and vector storage
def create_vector_store(texts):
    chunks = split_text(texts)
    docs= [Document(page_content=c) for c in chunks]
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vector_store = FAISS.from_documents(docs, embeddings)
    return vector_store
   



