# 🚀 VARYNT ML Retrieval System

## 📌 Overview

This project is a lightweight ML-powered retrieval system designed for SaaS platforms like VARYNT/KeaBuilder.

The system stores user inputs, generates vector representations, and retrieves the most relevant matches in real time using similarity search.

It demonstrates practical ML system design focused on retrieval, personalization, and scalable backend workflows.

---

## 🎯 Features

- Real-time similarity retrieval
- Dynamic input storage
- TF-IDF vectorization
- Cosine similarity matching
- FastAPI backend
- JSON API responses
- Lightweight ML architecture

---

## ⚙️ System Flow

User Input → Vectorization → Similarity Search → Top Match Retrieval

---

## 🧠 ML Capabilities

### Input Storage
The system stores user inputs dynamically through API endpoints.

### Vectorization
Inputs are converted into numerical vectors using TF-IDF vectorization.

### Similarity Matching
Cosine similarity is used to compare vectors and retrieve the most relevant stored input.

---

## 🛠️ Tech Stack

- Python
- FastAPI
- scikit-learn
- TF-IDF
- Cosine Similarity
- Pydantic

---

## 📁 Project Structure

```bash
varynt-ml-retrieval-system/
│── main.py
│── retrieval.py
│── store.py
│── models.py
│── sample_inputs.json
│── architecture_notes.md
│── requirements.txt
│── README.md
```

---

## ▶️ Run Locally

### Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start API server

```bash
uvicorn main:app --reload
```

---

## 📡 API Endpoints

### POST `/retrieve`

Example Input:

```json
{
  "query": "I need pricing urgently"
}
```

Example Output:

```json
{
  "query": "I need pricing urgently",
  "top_match": "I want pricing for premium package",
  "similarity_score": 0.78
}
```

---

### POST `/store`

Example Input:

```json
{
  "text": "Need enterprise pricing"
}
```

---

## ⚖️ Design Decisions & Trade-offs

### Why TF-IDF?
- Lightweight and fast
- Simple to implement
- Works well for practical retrieval tasks

### Why not embeddings/vector DBs?
To keep the solution lightweight and aligned with assessment constraints.

In production, this system could be upgraded to:
- embedding models
- semantic retrieval
- vector databases like FAISS or Pinecone

---

## 🚀 Future Improvements

- Semantic embeddings
- Vector database integration
- Hybrid retrieval pipelines
- Personalized ranking
- Caching layer
- Distributed retrieval services

---

## 🎥 Demo

Loom Video: https://www.loom.com/share/d27305d421c748f49bfe5e951b6c5d54

---

## ✅ Conclusion

This project demonstrates practical ML engineering focused on retrieval systems, real-time similarity matching, scalable API design, and lightweight production-aware architecture.