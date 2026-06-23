# Semantic Routing Demo

A Python application demonstrating Semantic Routing using
Sentence Transformers and FastAPI.

## Features

- Semantic intent detection
- Embedding-based routing
- FastAPI REST API
- Unit Tests
- Virtual Environment support

## Setup

### Clone

git clone <repository-url>

### Create Virtual Environment

python -m venv venv

Windows

venv\Scripts\activate

Linux/Mac

source venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

### Run

uvicorn app.main:app --reload

### API

POST /route

{
    "query":"Suggest a cafe"
}

Response

{
    "route":"restaurant",
    "score":0.91
}