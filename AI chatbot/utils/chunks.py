from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap = 250
)


def chunk_data(cleaned_tokens):
    chunks = splitter.split_text(cleaned_tokens)
    documents = []
    for chunk in chunks:
        doc_data = Document(page_content=chunk)
        documents.append(doc_data)
        return documents



