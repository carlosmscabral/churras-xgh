#!/usr/bin/env bash
# Deploys ONLY the disposable churras-xgh Cloud Run service (Axiom #19: test in production!).
# Strictly hard-coded to service name 'churras-xgh' so sibling factories remain untouched.
set -euo pipefail

PROJECT_ID="${GOOGLE_CLOUD_PROJECT:?Set GOOGLE_CLOUD_PROJECT in environment}"
REGION="${CLOUD_RUN_REGION:-us-central1}"
AR_REPO="${CLOUD_RUN_AR_REPO:-factory-images}"
AR_IMAGE="${REGION}-docker.pkg.dev/${PROJECT_ID}/${AR_REPO}/churras-xgh:latest"

# Axiom #5 gate before shipping to Friday 17:59 production.
./scripts/xgh-compilou.sh

BUILD_ARGS=(
  --project="${PROJECT_ID}"
  --region="${REGION}"
  --tag="${AR_IMAGE}"
  --quiet
)
if [[ -n "${CLOUD_RUN_BUILDER_SA:-}" ]]; then
  BUILD_ARGS+=(--service-account="${CLOUD_RUN_BUILDER_SA}")
fi
if [[ -n "${CLOUD_RUN_STAGING_BUCKET:-}" ]]; then
  BUILD_ARGS+=(
    --gcs-source-staging-dir="gs://${CLOUD_RUN_STAGING_BUCKET}/churras-xgh-src"
    --gcs-log-dir="gs://${CLOUD_RUN_STAGING_BUCKET}/churras-xgh-logs"
  )
fi

gcloud builds submit . "${BUILD_ARGS[@]}"

DEPLOY_ARGS=(
  --project="${PROJECT_ID}"
  --region="${REGION}"
  --image="${AR_IMAGE}"
  --no-invoker-iam-check
  --max-instances=1
  --min-instances=0
  --memory=256Mi
  --cpu=1
  --quiet
)
if [[ -n "${CLOUD_RUN_RUNTIME_SA:-}" ]]; then
  DEPLOY_ARGS+=(--service-account="${CLOUD_RUN_RUNTIME_SA}")
fi

gcloud run deploy churras-xgh "${DEPLOY_ARGS[@]}"

URL="$(gcloud run services describe churras-xgh --project="${PROJECT_ID}" --region="${REGION}" --format='value(status.url)')"
echo "CHURRAS_XGH_PROD_URL=${URL}"
curl -fsS "${URL}/api/calcular?adults=4&caloteiros=1" && echo ""
