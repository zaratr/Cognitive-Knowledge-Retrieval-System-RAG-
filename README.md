# Cognitive Knowledge Retrieval System (RAG)

A containerized Generative AI solution using Python and Vector Databases to automate information retrieval from unstructured corporate documentation.

## Setup

1.  **Environment Variables**:
    Create a `.env` file in the root directory and add your Google API Key:
    ```bash
    GOOGLE_API_KEY=your_api_key_here
    ```

2.  **Install Dependencies** (Local):
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run with Docker**:
    ```bash
    docker-compose up --build
    ```

## Usage

1.  **Ingest Data**:
    Place your PDF files in the `data/` directory.
    Run the ingestion script:
    ```bash
    python ingest.py
    ```

2.  **Query**:
    Ask a question:
    ```bash
    python query.py "What is the main topic of the document?"
    ```
