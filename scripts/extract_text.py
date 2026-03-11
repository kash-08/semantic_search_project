import os
import PyPDF2

def load_documents(folder):

    documents = []

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            path = os.path.join(folder, file)

            with open(path, "rb") as pdf_file:

                reader = PyPDF2.PdfReader(pdf_file)

                text = ""

                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text

            documents.append({
                "text": text,
                "path": path,
                "name": file
            })

    return documents