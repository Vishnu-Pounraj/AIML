import pytesseract
from PIL import Image
import fitz 
import os

PDF_PATH ="C:/Users/Vishnu/Downloads/P__VISHNU_AI_Developer (1).pdf"
def extract_pdf_images(pdf_path, output_folder="images"):

    os.makedirs(output_folder, exist_ok=True)
    pdf = fitz.open(pdf_path)
    images = []

    for page_num, page in enumerate(pdf, start=1):
        for img_index, img in enumerate(page.get_images(full=True), start=1):
            xref = img[0]
            base_image = pdf.extract_image(xref)

            image_bytes = base_image["image"]
            image_ext = base_image["ext"]

            image_name = f"{output_folder}/page_{page_num}_img_{img_index}.{image_ext}"

            with open(image_name, "wb") as f:
                f.write(image_bytes)

            images.append(image_name)

    return images

images = extract_pdf_images(PDF_PATH)

def extract_image_text(images):
    img_text =[]
    for img in images:
        image = Image.open(img)
        text = pytesseract.image_to_string(image)
        img_text.append(text)
    return img_text
