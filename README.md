# CloudFolio – Azure Portfolio Deployment and Application Monitoring

## 1. Project Overview

CloudFolio is a cloud-based portfolio website demonstrating Azure application hosting, serverless backend development, cloud storage integration, containerization, Kubernetes deployment, CI validation, and application monitoring.

The project combines Microsoft Azure services with open-source DevOps and monitoring technologies.

**Live website:** https://black-rock-06cb6ca0f.6.azurestaticapps.net

## 2. Project Objectives

- Develop and deploy a responsive portfolio website.
- Host the frontend using Azure Static Web Apps.
- Develop a Python serverless backend using Azure Functions.
- Store contact form submissions in Azure Blob Storage.
- Define and inspect infrastructure using Azure Bicep.
- Automate project validation using GitHub Actions.
- Containerize the frontend and backend using Docker.
- Demonstrate Kubernetes deployment using Minikube.
- Monitor website availability and response time using Prometheus, Grafana, and Blackbox Exporter.

## 3. Technologies Used

| Category | Technologies |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python 3.12, Azure Functions |
| Cloud Platform | Microsoft Azure |
| Object Storage | Azure Blob Storage |
| Frontend Hosting | Azure Static Web Apps |
| Infrastructure as Code | Azure Bicep |
| CI | GitHub Actions |
| Containers | Docker, Docker Compose |
| Container Orchestration | Kubernetes, Minikube |
| Local Storage Emulator | Azurite |
| Monitoring | Prometheus, Grafana |
| Availability Monitoring | Blackbox Exporter |
| Version Control | Git, GitHub |

## 4. Architecture

### Azure-hosted components

- Azure Static Web Apps hosts the public portfolio frontend.
- Azure Functions provides the contact form API.
- Azure Blob Storage stores submitted contact messages as JSON blobs.
- Azure Bicep provides a reference template for existing Azure resources.

### Locally demonstrated components

- Docker containers package the frontend and backend.
- Minikube runs the Kubernetes frontend and backend deployments.
- Azurite emulates Azure Blob Storage for local development.
- Prometheus collects monitoring metrics.
- Blackbox Exporter probes the Kubernetes website through the local frontend port-forward.
- Grafana displays monitoring dashboards.

The local Kubernetes and monitoring environment is separate from the publicly deployed Azure website.

## 5. Key Features

### Portfolio Website

Responsive portfolio containing profile information, technical skills, project descriptions, and a contact form.

### Contact Form API

The Python Azure Functions backend provides:

- `POST /api/contact` – validates and processes contact submissions.
- `GET /api/health` – reports backend health.

### Azure Blob Storage Integration

Contact submissions are stored in the private `contact-messages` container in Azure Blob Storage.

Successful submissions to the deployed application have been verified in the Azure Portal.

### Docker Containerization

Separate Docker images are used for the frontend and backend.

Both frontend and backend Docker image builds have been verified successfully.

### Kubernetes Deployment

The local Minikube cluster contains:

- Frontend Deployment and NodePort Service.
- Backend Deployment and ClusterIP Service.
- Nginx reverse proxy configuration.
- Kubernetes Secret for storage configuration.
- Kustomize configuration in `kubernetes/kustomization.yaml`.
- `IfNotPresent` image pull policies for local image reuse.

Kustomize build and Kubernetes server-side dry-run validation passed. Both deployments rolled out successfully. The frontend and backend pods were verified Running with zero restarts. Backend health and frontend-to-backend Nginx proxy tests returned HTTP 200.

Local Kubernetes contact submissions have been tested using Azurite.

### GitHub Actions

The CI workflow checks project files, validates Python syntax, installs backend development dependencies, runs automated pytest tests, builds the Bicep template, and builds frontend and backend Docker images.

Four backend tests passed locally. Both frontend and backend CI Docker image builds also completed successfully.

The workflow is configured for pushes and pull requests to the main branch.

**Latest hosted CI verification:**

- Workflow run: #6
- Commit: `a6deb81`
- Result: Successful
- Duration: Approximately 1 minute 18 seconds

Python validation, backend tests, Bicep validation, and frontend and backend Docker image builds passed.

## 6. Monitoring

Monitoring components:

| Component | Local address |
|---|---|
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Blackbox Exporter | http://localhost:9115 |

Grafana dashboards:

- Infrastructure Monitoring: http://localhost:3000/d/ad6bsww/cloudfolio-infrastructure-monitoring
- Website Monitoring: http://localhost:3000/d/adj8tb7/cloudfolio-website-monitoring

Important metrics:

- `probe_success` – indicates whether the website probe succeeds.
- `probe_duration_seconds` – measures probe response time.
- `probe_http_status_code` – reports the HTTP response code.
- `up` – indicates monitoring target health.

### Monitoring Verification

- Prometheus targets are active.
- Blackbox website probe returned HTTP 200.
- `probe_success = 1`.
- Grafana website availability value was 1.
- Latest observed website response time was approximately 20 milliseconds.
- Grafana infrastructure and website dashboards were verified.

**Monitoring limitation:** The current Blackbox Exporter target uses `host.docker.internal:8088`. The Kubernetes frontend port-forward must remain active for this monitoring target to work.

The monitoring stack runs locally and is not hosted in Azure.

## 7. Infrastructure as Code

The Bicep template in `infrastructure/main.bicep` references existing Azure resources and exposes their identifiers and selected properties as outputs.

It is an existing-resource reference and inventory template. It does not create or modify Azure resources.

The deployment parameters identify the existing Storage Account, Function App, hosting plan, and Static Web App.

The template exposes 17 outputs describing the existing resources. Bicep build validation passed.

## 8. Project Structure

```text
CloudFolio-Azure/
├── .github/
│   └── workflows/
│       └── ci.yml
├── backend/
│   ├── function_app.py
│   ├── host.json
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DEPLOYMENT.md
│   └── PROJECT_EVIDENCE.md
├── infrastructure/
│   ├── main.bicep
│   ├── main.json
│   └── main.parameters.json
├── kubernetes/
│   ├── cloudfolio-backend.yaml
│   ├── cloudfolio-web.yaml
│   └── nginx-kubernetes.conf
├── monitoring/
│   ├── blackbox/
│   └── prometheus/
├── assets/
├── Dockerfile
├── nginx.conf
├── docker-compose.monitoring.yml
├── index.html
├── style.css
├── script.js
├── .dockerignore
├── .gitignore
└── README.md
```

## 9. Project Verification Status

| Component | Status |
|---|---|
| Portfolio frontend | Deployed to Azure |
| Azure Functions backend | Deployed and health-tested |
| Azure Blob contact storage | Submission verified |
| Docker frontend/backend | Local builds verified |
| Kubernetes frontend/backend | Running in local Minikube; health and proxy tests passed |
| Kustomize configuration | Build and server-side dry run passed |
| Backend automated tests | 4 pytest tests passed locally |
| Docker CI image builds | Frontend and backend builds passed |
| Local Azurite integration | Contact submission verified |
| Prometheus | Healthy |
| Grafana | Healthy |
| Blackbox Exporter | Healthy |
| Website availability probe | HTTP 200; `probe_success = 1` |
| Website response time | Approximately 20 ms |
| Bicep template | Build validation passed; 17 outputs verified |
| GitHub Actions workflow | Hosted workflow run #6 successful |

## 10. Known Limitations

- Kubernetes is deployed using local Minikube, not Azure Kubernetes Service (AKS).
- Prometheus, Grafana, and Blackbox Exporter run locally, not as Azure-hosted monitoring services.
- The Blackbox website probe depends on the local frontend port-forward.
- The Bicep template references existing Azure resources rather than provisioning new resources.
- Automated deployment from GitHub Actions to Azure is not yet configured.
- Azure Monitor and Log Analytics integration remains a future improvement.
- The local Kubernetes Functions host reports an AzureWebJobsStorage access warning, although its backend health function responds successfully. This is a local runtime warning and should not be confused with the deployed Azure Function App.

## 11. Future Improvements

- Implement automated Azure deployment through GitHub Actions.
- Develop Bicep provisioning modules for authorized new resources.
- Deploy the Kubernetes application to Azure Kubernetes Service.
- Establish persistent, cloud-hosted monitoring.
- Integrate Azure Monitor and Application Insights.
- Improve deployment automation and operational alerting.

## 12. Author

**Shana Jasmin**

BCA Graduate | Cloud Computing Enthusiast