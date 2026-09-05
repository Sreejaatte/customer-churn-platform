A machine learning and backend project that predicts customer churn using customer data and exposes the prediction through a FastAPI REST API.

## Overview

Customer churn prediction can help businesses identify customers who may be likely to leave a service.

This project combines a machine learning model with a backend API to provide churn predictions.

## Features

- Customer churn prediction
- Data preprocessing
- Feature engineering
- Machine learning model training
- REST API for predictions
- PostgreSQL database
- Redis caching
- JWT authentication
- Docker support
- Automated testing
- Monitoring support

## Tech Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic

### Machine Learning
- XGBoost
- Scikit-learn
- Pandas
- NumPy

### Database & Caching
- PostgreSQL
- Redis

### DevOps
- Docker
- Docker Compose
- GitHub Actions
- Kubernetes

### Testing & Monitoring
- Pytest
- Prometheus
- Grafana

## Architecture


Client
   ↓
FastAPI API
   ↓
Authentication
   ↓
Prediction Service
   ↓
ML Model
   ↓
PostgreSQL
   ↓
Redis Cache
API Endpoints
Login
POST /api/v1/auth/login
Churn Prediction
POST /api/v1/predict/churn
Health Check
GET /health
Machine Learning Workflow
Customer Data
     ↓
Data Cleaning
     ↓
Feature Engineering
     ↓
Model Training
     ↓
Model Evaluation
     ↓
Prediction
     ↓
FastAPI Response
Running Locally
Clone the repository
git clone https://github.com/Sreejaatte/customer-churn-platform.git
cd customer-churn-platform
Install dependencies
pip install -r requirements.txt
Run with Docker Compose
docker compose up --build

The API can then be accessed through the configured local port.

Testing

Run the test suite with:

pytest

Future Improvements
Improve model evaluation
Add additional ML models
Add model versioning
Improve monitoring
Add more detailed prediction explanations
License

MIT
