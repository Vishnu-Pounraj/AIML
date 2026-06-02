from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
ggh ;kjdshdj lhadhld AI.
jdodo vishnu karu usj
 """

splitter = RecursiveCharacterTextSplitter(

    chunk_size =50,
    chunk_overlap = 10
)
chunks = splitter.split_text(text)
print(chunks)