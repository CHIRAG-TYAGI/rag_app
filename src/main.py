# rag-app/src/main.py

from pdf_reader import read_pdfs_from_folder
from retriever import Retriever
from generator import Generator

def main():
    folder_path = "./pdfs"  # Changed to correct relative path
    print("Reading PDFs...")
    documents = read_pdfs_from_folder(folder_path)
    if not documents:
        print("No PDF documents found.")
        return

    retriever = Retriever(documents)
    generator = Generator()

    while True:
        query = input("\nAsk a question (or type 'exit'): ")
        if query.lower() == 'exit':
            break
        relevant_docs = retriever.retrieve(query)
        answer = generator.generate_answer(relevant_docs)
        print("\nAnswer:\n", answer)

if __name__ == "__main__":
    main()