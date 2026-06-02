from utils.embedding_data import embedding_model 
from langchain_chroma import Chroma
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever

embeddings = embedding_model

def hybrid_retriever(chunk_data):
    vector_store=Chroma.from_documents(
        documents=chunk_data,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )

    vector_retriever = vector_store.as_retriever(
        search_type ="similarity",
        search_kwargs ={"k":3}

    )

    bm25_retriever = BM25Retriever.from_documents(chunk_data)
    bm25_retriever.k = 3
    retriever = EnsembleRetriever(
        retrievers=[bm25_retriever, vector_retriever],
        weights=[0.5, 0.5]
    )
    return retriever