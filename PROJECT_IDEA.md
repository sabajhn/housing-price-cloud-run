# Project idea

Build and deploy a California Housing Price Prediction API on Google Cloud Run.

The model predicts `median_house_value` from location, housing characteristics, income, and ocean proximity.

## Why this works well for the hackathon

- The dataset is not too small and not too large.
- The task is clear: supervised regression.
- The demo is simple: send JSON data and receive a predicted house value.
- The deployment architecture is exactly aligned with the lab: train model, pickle model, expose FastAPI endpoint, dockerize, deploy on Cloud Run.

## Suggested pitch structure

1. Problem: estimate house value from district-level housing information.
2. Dataset: 20,640 rows, 9 input features, target is `median_house_value`.
3. Model: preprocessing pipeline + gradient boosting regression model.
4. API: FastAPI `/predict/` endpoint.
5. Deployment: Docker image built with Cloud Build and served through Cloud Run.
6. Cost: include a Cloud Run monthly cost estimate and explain max instances = 1.
7. Demo: call `/docs` and send one prediction request.
