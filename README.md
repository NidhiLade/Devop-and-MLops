# KT Practical Exam – Starter Kit

This repository contains the starter code for your 2-hour exam.

## Contains
- FastAPI app with TODOs
- ML training skeleton
- DVC pipeline placeholder
- Dockerfile + Docker Compose (incomplete)
- GitHub Actions workflow (TODO)

## Your Tasks
You must:
1. Set up DVC + MLflow
2. Train model → save as api/model.pkl
3. Implement API prediction
4. Add email alerts on failure
5. Dockerize and run with docker-compose
6. Push everything to a NEW public GitHub repo
* Project Workflow
* How to Run Locally
* How to Run Using Docker
* Tools Used

---#  Project Workflow
1 Clone the repository
2 Initialize Git & DVC
3 Track dataset using DVC
4 Train model using `train.py`
5 Track metrics (MAE, RMSE) using MLflow
6 Save trained model as `model.pkl`
7 Serve model using FastAPI
8 Containerize application using Docker
9 Automate pipeline using GitHub Actions (CI/CD)

---
 ▶ How to Run Locally

## 🔹 Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```
---##  Step 2: Train Model

```bash
python train.py
```
To view MLflow experiments:
```bash
mlflow ui
```
Open:
http://127.0.0.1:5000
```
## 🔹 Step 3: Run FastAPI Server

```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

Open in browser:

```
http://localhost:8000/docs
```

---

# 🐳 How to Run Using Docker

## 🔹 Step 1: Build Docker Image

```bash
docker build -t model-api .
```

---

## 🔹 Step 2: Run Container

```bash
docker run -p 8000:8000 model-api
```
Access API at:
```
http://localhost:8000/docs
```

---

## 🔹 Run with Docker Compose (API + Redis)

```bash
docker compose up --build
```

---

# 🛠 Tools Used

* Python– Programming language
* FastAPI – Model API framework
* Scikit-learn – Model training
* MLflow– Experiment tracking
* DVC – Data version control
* Docker – Containerization
* Docker Compose – Multi-container setup
* Git & GitHub – Version control
* GitHub Actions – CI/CD automation

---















# MLOps Lab Exam Project

## Project Description
This project demonstrates a simple ML pipeline using:
- GitHub Actions (CI/CD)
- DVC for data versioning
- MLflow for experiment tracking
- Docker containerization

## How to Run Locally
pip install -r requirements.txt
python src/train.py

## DVC Commands
dvc init
dvc add data/data.csv

## Run MLflow UI
mlflow ui

## Run with Docker
docker build -t ml-app .
docker run ml-app
