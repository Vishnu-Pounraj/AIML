from langchain_huggingface import HuggingFaceEmbeddings

model = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-V2"
)

text = ["Vishnu"]

embedding = model.embed_documents(text)

print(embedding)