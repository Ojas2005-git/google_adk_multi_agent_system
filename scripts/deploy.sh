#!/bin/bash
# Script to deploy the application to Google Cloud Run
set -e

PROJECT_ID=$(gcloud config get-value project)
SERVICE_NAME="adk-multi-agent-system"
REGION="us-central1"

echo "Deploying $SERVICE_NAME to Google Cloud Run in $REGION..."

gcloud builds submit --config deployment/cloudbuild.yaml .

gcloud run deploy $SERVICE_NAME \
  --image gcr.io/$PROJECT_ID/$SERVICE_NAME \
  --region $REGION \
  --platform managed \
  --allow-unauthenticated \
  --set-env-vars="APP_ENV=production"

echo "Deployment complete!"
