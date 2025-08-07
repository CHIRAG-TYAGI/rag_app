# Retrieval-Augmented Generation (RAG) Application

This project implements a Retrieval-Augmented Generation (RAG) application in Python that reads PDF files and provides answers based on the content of those files.

## Project Structure

```
rag-app
├── src
│   ├── main.py          # Entry point of the application
│   ├── pdf_reader.py    # PDF reading and text extraction
│   ├── retriever.py     # Document retrieval based on queries
│   ├── generator.py     # Answer generation from retrieved documents
│   └── utils.py         # Utility functions for various tasks
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

## Installation

To set up the project, clone the repository and install the required dependencies. You can do this by running:

```bash
pip install -r requirements.txt
```

## Usage

1. Place your PDF files in a designated directory.
2. Run the application using the following command:

```bash
python src/main.py
```

3. Follow the prompts to input your query, and the application will provide answers based on the content of the PDF files.

## Components

- **PDFReader**: This class is responsible for loading PDF files and extracting text from them.
- **Retriever**: This class retrieves relevant documents based on user queries and filters them for relevance.
- **Generator**: This class generates coherent answers based on the filtered documents.
- **Utils**: Contains helper functions for text preprocessing and formatting.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.