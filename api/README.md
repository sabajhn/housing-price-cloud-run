# California Housing Price Prediction API

This project trains a regression model on `housing.csv` and deploys it as a FastAPI service.

## Target

`median_house_value`

## Features

- longitude
- latitude
- housing_median_age
- total_rooms
- total_bedrooms
- population
- households
- median_income
- ocean_proximity

## Local usage

```bash
poetry install --no-root
poetry run python train.py
poetry run uvicorn api.main:app --host 0.0.0.0 --port 8080 --reload
```

Open:

```text
http://127.0.0.1:8080/docs
```

Test prediction:

```bash
poetry run python predict.py
```

## Docker local test

```bash
docker build -t housing-api:v1 .
docker run -p 8080:8080 housing-api:v1
```

## Cloud Run deployment

```bash
gcloud builds submit --tag gcr.io/<project-id>/housing-api:v1
```

Then create a Cloud Run service from that image, allow unauthenticated requests, and set maximum instances to 1 for the hackathon budget.
