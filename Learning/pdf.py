import fitz

pdf = fitz.open("c:/Users/Vishnu/Documents/20251212_2038000110320081.pdf")
all_text = ""

# for page in pdf :
#     text = page.get_text()
#     all_text += text
# print(all_text)

for page_number , page in enumerate(pdf):
    text = page.get_text()
    print(f"\n --page number {page_number +1}--") 
    print (text)