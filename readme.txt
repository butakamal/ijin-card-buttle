Google Cloud Run deployment memo

Project ID: rekishi-game-20260723
Region: asia-northeast1
Service name: dojo-game
Public URL: https://dojo-game-959529239117.asia-northeast1.run.app

Prerequisites
- gcloud is installed and authenticated
- Billing is enabled for the project
- The build service account exists: cloud-run-build@rekishi-game-20260723.iam.gserviceaccount.com

Set the active project
gcloud config set project rekishi-game-20260723

Deploy from the current folder
gcloud run deploy dojo-game --source . --region asia-northeast1 --allow-unauthenticated --build-service-account projects/rekishi-game-20260723/serviceAccounts/cloud-run-build@rekishi-game-20260723.iam.gserviceaccount.com

Useful commands
gcloud run services describe dojo-game --region asia-northeast1
gcloud run services logs read dojo-game --region asia-northeast1
gcloud run services update-traffic dojo-game --to-latest --region asia-northeast1

Notes
- The frontend loads card data from card.json.
- If source deploy fails with Cloud Build permission errors, confirm the build service account is used instead of the default compute service account.
