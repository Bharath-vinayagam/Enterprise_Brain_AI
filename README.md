# Enterprise Brain AI

Enterprise Brain AI is an AWS Documentation Assistant built using Retrieval-Augmented Generation (RAG).

The system allows users to ask questions about AWS services such as:

* Amazon S3
* Amazon EC2
* AWS Lambda
* IAM
* VPC
* Amazon Bedrock
* Amazon SageMaker
* AWS Well-Architected Framework
* AWS Security Best Practices

The assistant retrieves relevant information from AWS documentation using Hybrid Search (Vector Search + BM25), reranks the results, and generates answers using an LLM.

---

# Features

### RAG Pipeline

* Query Rewriting
* Service Detection
* Vector Search using ChromaDB
* BM25 Keyword Search
* Cross-Encoder Reranking
* LLM Response Generation

### AWS Documentation Support

Currently supports:

* S3
* EC2
* IAM
* Lambda
* VPC
* Bedrock
* SageMaker
* MCP
* AWS Security Best Practices
* AWS Cloud Adoption Framework
* AWS Well-Architected Framework

### Chat Memory

Maintains recent conversation history to answer follow-up questions.

Example:

User:

> What is S3?

User:

> Can I encrypt objects?

User:

> How do I control access?

The system automatically understands that the follow-up questions refer to Amazon S3.

---

# Architecture

User Question

↓

Query Rewriter

↓

Service Detector

↓

Vector Search (ChromaDB)

*

BM25 Search

↓

Merge Results

↓

Cross Encoder Reranker

↓

LLM

↓

Final Answer

---

# Project Structure

```text
enterprise_brain_ai/

├── data/
│   └── aws/
│
├── chroma_db/
│
├── src/
│   ├── loaders/
│   ├── retrieval/
│   ├── vectorstore/
│   ├── rag/
│   ├── llm/
│   ├── memory/
│   └── ui/
│
├── requirements.txt
├── README.md
└── .env
```

# Requirements

## Python

Recommended:

```bash
Python 3.11
```

## Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

Main packages used:

```text
chromadb
sentence-transformers
transformers
torch
langchain
langchain-text-splitters
rank-bm25
streamlit
pypdf
python-dotenv
```

---

# Download AWS Documentation

Place AWS PDFs inside:

```text
data/aws/
```

Example:

```text
data/aws/

├── s3-ug.pdf
├── ec2-ug.pdf
├── iam-ug.pdf
├── lambda-dg.pdf
├── vpc-ug.pdf
├── bedrock-ug.pdf
```

---

# Generate Embeddings

Delete old vector database:

PowerShell

```powershell
Remove-Item -Recurse -Force chroma_db
```

Generate embeddings:

```bash
python -m src.vectorstore.store_embeddings
```

This will:

* Load PDFs
* Split text into chunks
* Generate embeddings
* Store vectors in ChromaDB

---

# Run the Application

```bash
streamlit run src/ui/streamlit_app.py
```

Application opens at:

```text
http://localhost:8501
```

---

# Example Questions

```text
What is Amazon S3?

Can I encrypt S3 objects?

How do I control access?

What is IAM?

How do Lambda functions work?

What is a VPC?
```

---

# Current Limitations

* Uses local PDFs only
* Limited to downloaded AWS documentation
* Retrieval quality depends on chunking strategy
* CPU embedding generation can be slow
* No citation verification beyond retrieved chunks

---

# Future Improvements

* Metadata-aware retrieval
* Better PDF parsing
* Parent-Child Retrieval
* Hybrid Search Score Fusion
* Multi-query Retrieval
* AWS Architecture Diagram Generation
* Bedrock Integration
* Agentic RAG
* Knowledge Graph Search
* Feedback-based Learning

---

# Author

Bharath Vinayagam

AI Engineer | RAG | Generative AI | AWS AI Solutions
