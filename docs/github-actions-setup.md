# GitHub Actions Setup

This project uses Workload Identity Federation so GitHub Actions can deploy to Google Cloud without a downloaded service account key.

## What the workflow does

Pull requests:

```text
checkout -> install Python -> install dependencies -> pytest
```

Pushes to `main`:

```text
checkout -> test -> exchange GitHub OIDC token for Google credentials -> deploy App Engine
```

## One-time variables

```powershell
$PROJECT_ID="llm-rag-project-496221"
$PROJECT_NUMBER="732927917166"
$POOL_ID="github-actions-pool"
$PROVIDER_ID="github-provider"
$SERVICE_ACCOUNT_ID="github-app-engine-deployer"
$SERVICE_ACCOUNT_EMAIL="$SERVICE_ACCOUNT_ID@$PROJECT_ID.iam.gserviceaccount.com"
$GITHUB_REPO="Sanjeet314/media-notes-api"
```

This must match the GitHub repository exactly: `Sanjeet314/media-notes-api`.

## Enable APIs

```powershell
gcloud services enable iam.googleapis.com iamcredentials.googleapis.com sts.googleapis.com appengine.googleapis.com cloudbuild.googleapis.com
```

## Create deploy service account

```powershell
gcloud iam service-accounts create $SERVICE_ACCOUNT_ID `
  --display-name="GitHub App Engine Deployer"
```

## Grant deploy permissions

```powershell
gcloud projects add-iam-policy-binding $PROJECT_ID `
  --member="serviceAccount:$SERVICE_ACCOUNT_EMAIL" `
  --role="roles/appengine.deployer"

gcloud projects add-iam-policy-binding $PROJECT_ID `
  --member="serviceAccount:$SERVICE_ACCOUNT_EMAIL" `
  --role="roles/appengine.serviceAdmin"

gcloud projects add-iam-policy-binding $PROJECT_ID `
  --member="serviceAccount:$SERVICE_ACCOUNT_EMAIL" `
  --role="roles/storage.objectAdmin"

gcloud projects add-iam-policy-binding $PROJECT_ID `
  --member="serviceAccount:$SERVICE_ACCOUNT_EMAIL" `
  --role="roles/cloudbuild.builds.editor"

gcloud projects add-iam-policy-binding $PROJECT_ID `
  --member="serviceAccount:$SERVICE_ACCOUNT_EMAIL" `
  --role="roles/serviceusage.serviceUsageConsumer"
```

## Create Workload Identity pool

```powershell
gcloud iam workload-identity-pools create $POOL_ID `
  --project=$PROJECT_ID `
  --location="global" `
  --display-name="GitHub Actions Pool"
```

## Create GitHub OIDC provider

```powershell
gcloud iam workload-identity-pools providers create-oidc $PROVIDER_ID `
  --project=$PROJECT_ID `
  --location="global" `
  --workload-identity-pool=$POOL_ID `
  --display-name="GitHub provider" `
  --issuer-uri="https://token.actions.githubusercontent.com" `
  --attribute-mapping="google.subject=assertion.sub,attribute.repository=assertion.repository,attribute.ref=assertion.ref" `
  --attribute-condition="assertion.repository == '$GITHUB_REPO'"
```

## Allow this GitHub repo to impersonate the deploy service account

```powershell
gcloud iam service-accounts add-iam-policy-binding $SERVICE_ACCOUNT_EMAIL `
  --project=$PROJECT_ID `
  --role="roles/iam.workloadIdentityUser" `
  --member="principalSet://iam.googleapis.com/projects/$PROJECT_NUMBER/locations/global/workloadIdentityPools/$POOL_ID/attribute.repository/$GITHUB_REPO"
```

## Get the provider name

```powershell
gcloud iam workload-identity-pools providers describe $PROVIDER_ID `
  --project=$PROJECT_ID `
  --location="global" `
  --workload-identity-pool=$POOL_ID `
  --format="value(name)"
```

Save the output as the GitHub secret:

```text
GCP_WORKLOAD_IDENTITY_PROVIDER
```

Save this as the second GitHub secret:

```text
GCP_DEPLOY_SERVICE_ACCOUNT=github-app-engine-deployer@llm-rag-project-496221.iam.gserviceaccount.com
```
