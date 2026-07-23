Google Cloud Run deployment memo

偉人カードバトル - ゲーム概要

概要
- 歴史上の偉人カードを使って CPU と対戦するブラウザゲームです。
- 各ラウンドごとに勝負軸（武力・知力・影響など）に基づいて勝敗が決まります。
- 相性補正（例: 武将>指導者>学者>芸術家>武将）を考えてカードを選ぶのがポイントです。

主なルール
- 5ラウンド制で、最終的に獲得ラウンド数が多い側が勝利します。
- プレイヤーと CPU は手札からカードを選択して同時に公開します。
- カードごとの能力値と相性補正を合算してラウンド勝敗を判定します。

データと構成
- フロントエンド: index.html（HTML/CSS/JavaScript）
- バックエンド: main.py（Flask で静的ファイルを配信）
- カードデータ: card.json
- 依存関係: requirements.txt（Flask, gunicorn）

Google Cloud Run deployment memo

Project ID: <your-project-id>
Region: asia-northeast1
Service name: dojo-game
Public URL: https://dojo-game-959529239117.asia-northeast1.run.app

Prerequisites
- gcloud is installed and authenticated
- Billing is enabled for the project
- A user-managed build service account exists (for source deploy)

Set the active project
gcloud config set project <your-project-id>

Deploy from the current folder
gcloud run deploy dojo-game --source . --region asia-northeast1 --allow-unauthenticated --build-service-account projects/<your-project-id>/serviceAccounts/<your-build-sa>@<your-project-id>.iam.gserviceaccount.com

Useful commands
gcloud run services describe dojo-game --region asia-northeast1
gcloud run services logs read dojo-game --region asia-northeast1
gcloud run services update-traffic dojo-game --to-latest --region asia-northeast1

Notes
- The frontend loads card data from card.json.
- If source deploy fails with Cloud Build permission errors, confirm the build service account is used instead of the default compute service account.

Cloud Run troubleshooting memo
- Symptom: gcloud run deploy --source . fails with "Container import failed".
- Observation: some images produced by source deploy could not be imported by Cloud Run, while images built manually with Cloud Build could be deployed.
- Practical workaround: build and push an image first, then deploy with --image.

Recommended deployment flow (stable)
1) Build and push image
gcloud builds submit --tag asia-northeast1-docker.pkg.dev/<your-project-id>/cloud-run-source-deploy/dojo-game:<tag> .

2) Deploy the pushed image
gcloud run deploy dojo-game --image asia-northeast1-docker.pkg.dev/<your-project-id>/cloud-run-source-deploy/dojo-game:<tag> --region asia-northeast1 --allow-unauthenticated

3) Confirm revision and traffic
gcloud run revisions list --service dojo-game --region asia-northeast1

Notes for this repository
- Dockerfile is included and used for container builds.
- If source deploy keeps failing with ContainerImageImportFailed, prefer the stable flow above.
