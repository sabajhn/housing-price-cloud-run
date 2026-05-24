# California Housing Price Prediction on Google Cloud Run

This project deploys a machine learning model for predicting California median house values using a FastAPI backend and a Streamlit demo frontend.

The final application is deployed on Google Cloud Run and can be accessed publicly.

---

## Project Architecture

The project contains two Cloud Run services:

1. **housing-api**  
   A FastAPI backend that serves the trained machine learning model.

2. **housing-demo**  
   A Streamlit frontend demo that allows users to enter housing information and receive a predicted median house value.

---

## Dataset

This project uses the California Housing dataset stored in:

```text
api/data/housing.csv
```

### Target Variable

```text
median_house_value
```

### Input Features

The model uses the following input features:

- longitude
- latitude
- housing_median_age
- total_rooms
- total_bedrooms
- population
- households
- median_income
- ocean_proximity

---

## Model

The backend trains a `HistGradientBoostingRegressor` model using scikit-learn.

### Model Performance

The model achieved the following approximate results during training:

| Metric | Value |
|---|---:|
| MAE | 31,482 |
| RMSE | 46,912 |
| R² | 0.832 |

---

## FastAPI Backend

The backend exposes a prediction endpoint:

```text
POST /predict/
```

### API URL

```text
https://housing-api-898914330865.europe-west1.run.app
```

### API Documentation

FastAPI automatically provides interactive API documentation at:

```text
https://housing-api-898914330865.europe-west1.run.app/docs
```

Users can test the prediction endpoint directly from the `/docs` page.

---

## Streamlit Demo

The Streamlit demo provides a simple web interface for the model.

Users can:

1. Enter housing information.
2. Click the prediction button.
3. Receive a predicted median house value.

The Streamlit app communicates with the FastAPI backend through the deployed API URL.

---

## Deployment

### Deploy the API

From the project root:

```bash
cd api
gcloud builds submit --tag gcr.io/$PROJECT_ID/housing-api:v2 .

gcloud run deploy housing-api \
  --image gcr.io/$PROJECT_ID/housing-api:v2 \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated \
  --max-instances 1 \
  --port 8080
```

---

### Deploy the Streamlit Demo

From the `api` folder, move to the demo folder:

```bash
cd ../demo
gcloud builds submit --tag gcr.io/$PROJECT_ID/housing-demo:v1 .

gcloud run deploy housing-demo \
  --image gcr.io/$PROJECT_ID/housing-demo:v1 \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated \
  --max-instances 1 \
  --port 8080 \
  --set-env-vars API_URL=https://housing-api-898914330865.europe-west1.run.app
```

---

## Technologies Used

- Python
- pandas
- scikit-learn
- FastAPI
- Streamlit
- Docker
- Google Cloud Build
- Google Cloud Run

---

## How to Run Locally

### Run the API locally

```bash
cd api
uvicorn main:app --host 0.0.0.0 --port 8080 --reload
```

Then open:

```text
http://localhost:8080/docs
```

---

### Run the Streamlit demo locally

```bash
cd demo
streamlit run app.py
```

Make sure the demo app is using the correct API URL.

---

## GitHub Setup

Initialize Git:

```bash
git init
git status
```

Add all files:

```bash
git add .
git status
```

Commit the project:

```bash
git commit -m "Deploy housing price prediction API and Streamlit demo"
```

If Git asks for your name and email, run:

```bash
git config --global user.name "Saba Jahantighi"
git config --global user.email "sabajahantighi@gmail.com"
```

Then commit again:

```bash
git commit -m "Deploy housing price prediction API and Streamlit demo"
```

---

## Project Goal

The goal of this project is to demonstrate a complete machine learning deployment workflow:

1. Train a machine learning model.
2. Build a FastAPI backend for predictions.
3. Containerize the application with Docker.
4. Deploy the backend on Google Cloud Run.
5. Build a Streamlit frontend demo.
6. Deploy the frontend on Google Cloud Run.
7. Make the final application accessible to users online.
