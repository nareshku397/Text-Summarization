# Text Summarization Microservice (FastAPI + Transformers)

This project provides an **AI-powered text summarization API** built using **FastAPI** and **Hugging Face Transformers**.  


---

## 🚀 Overview

The Summarization Service allows you to send a block of text via REST API and get a concise summary generated using a pre-trained Transformer model.

## Tech Stack

Python FastAPI =>  High-performance async web framework with built-in validation. More reliable for a specific pupose microservice
Hugging Face Transformers => Hub of AI model. Used facebook/bart-large-cnn model
SQLite Database => Created a simple model to maintain records of data


## Prerequisites
Before running this project, ensure you have the following installed:

- **Python 3.10+**
- **pip** (Python package manager)
- **Git**
- (Optional) **Docker** for containerized deployment

---

## Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/summarizer-service.git
cd backend
python -m venv env
source env\bin\actiavte => Linux  ||  env\Scripts\activate => Windows
pip install -r requirements.txt
python -m app.main
