import os
import PyPDF2


class PDFReader:
    def __init__(self):
        self.pdf_path = None
        self.text = ""

    def load_pdf(self, pdf_path):
        self.pdf_path = pdf_path
        # Logic to load the PDF file goes here

    def extract_text(self):
        if not self.pdf_path:
            raise ValueError("No PDF file loaded.")
        # Logic to extract text from the loaded PDF goes here
        return self.text

    @staticmethod
    def read_pdfs_from_folder(folder_path):
        documents = []
        for filename in os.listdir(folder_path):
            if filename.lower().endswith('.pdf'):
                with open(os.path.join(folder_path, filename), 'rb') as f:
                    reader = PyPDF2.PdfReader(f)
                    text = ""
                    for page in reader.pages:
                        text += page.extract_text() or ""
                    documents.append(text)
        return documents


def read_pdfs_from_folder(folder_path):
    return PDFReader.read_pdfs_from_folder(folder_path)