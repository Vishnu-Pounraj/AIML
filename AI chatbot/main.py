from utils.pdf_reader import extract_pdf_text
from utils.ocr_reader import extract_image_text , extract_pdf_images
from utils.preprocessor import preprocess_text
from utils.chunks import chunk_data
from utils.vector_db import hybrid_retriever
from utils.llm import response_chat

PDF_PATH ="c:/Users/Vishnu/Downloads/P__VISHNU_AI_Developer (1).pdf"
def main():

    print(f"1.Extracting PDF ...\n")
    pdf_text = extract_pdf_text(PDF_PATH)
    print(f"----> PDF Text Extracted !...<-----\n")

    print(f"2.Getting Image Text ...\n")
    images = extract_pdf_images(PDF_PATH)
    image_text = extract_image_text(images)
    print("----> Processing Text from Image !...<-----")

    all_text = f"{pdf_text}+{image_text}"
    # print(all_text)

    print(f"3.Preprocessing Text ...\n")
    cleaned_text = preprocess_text(all_text)
    print("----> All the text be cleaned !...<-----")

    print(f"4.Creating chunk data ...\n")
    chunks = chunk_data(cleaned_text)
    print("----> Chunks are processed !...<-----")

    print(f"5.Creating retriever ...\n")
    retriever = hybrid_retriever(chunks)
    print("----> retriever created !...<-----")

    print(f"6.Opening Chatbot ...\n")
    return response_chat(retriever)



if __name__ == "__main__":
    main()
