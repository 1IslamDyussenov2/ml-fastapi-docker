# ML FastAPI Docker Project

##  Description
This project demonstrates a simple Machine Learning model deployed using FastAPI and Docker.

The model is trained on the Iris dataset and serves predictions via a REST API.

---

##  How to run locally

### 1. Install dependencies
```bash
pip install -r requirements.txt



### API Endpoints
GET /

Returns API status

{"message": "ML API is running"}
POST /predict

Input example:

[5.1, 3.5, 1.4, 0.2]

Output:

{"prediction": 0}


📊 Tech Stack
Python
FastAPI
Scikit-learn
Docker
NumPy