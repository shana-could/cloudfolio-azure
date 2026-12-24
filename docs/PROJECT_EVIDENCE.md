# CloudFolio Project Evidence



Use this checklist to collect genuine screenshots for project submission, demonstrations, and interviews.



Save screenshots in this folder. Do not include passwords, access tokens, connection strings, or other secrets.



## 1. Azure Deployment Evidence



\- \[ ] Public CloudFolio website loaded in a browser.

\- \[ ] Azure Static Web App resource overview.

\- \[ ] Azure Function App resource overview.

\- \[ ] Successful backend health endpoint response.

\- \[ ] Successful contact form submission.

\- \[ ] Azure Blob Storage contact-messages container showing a test submission, with private data hidden.



## 2. CI and Source Control Evidence



\- \[ ] GitHub repository main page.

\- \[ ] GitHub Actions workflow showing successful run #6 for commit `a6deb81`.

\- \[ ] CI job steps showing Python tests, Bicep validation, and Docker builds.



## 3. Docker and Kubernetes Evidence



\- \[ ] Docker images for the frontend and backend.

\- \[ ] Minikube node in Ready state.

\- \[ ] Kubernetes frontend and backend pods Running.

\- \[ ] Kubernetes Services and Deployments.

\- \[ ] CloudFolio website opened through the local Kubernetes port-forward.

\- \[ ] Successful backend health endpoint response through Kubernetes.



## 4. Monitoring Evidence



\- \[ ] Prometheus targets showing healthy monitoring jobs.

\- \[ ] Prometheus website probe showing `probe\_success = 1`.

\- \[ ] Grafana infrastructure dashboard.

\- \[ ] Grafana website monitoring dashboard showing availability and response time.

\- \[ ] Blackbox Exporter health endpoint.



## 5. Known Limitations to Disclose



\- Kubernetes is demonstrated locally using Minikube, not AKS.

\- Prometheus, Grafana, and Blackbox Exporter run locally.

\- The Blackbox target depends on the frontend port-forward.

\- The local Functions host has reported an AzureWebJobsStorage access warning, although HTTP health executions succeeded.

\- The Bicep template references existing resources and does not provision them.

\- Automated Azure deployment and Azure Monitor integration are future improvements.

