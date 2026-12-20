# CloudFolio – Azure Portfolio Deployment and Application Monitoring

## Project Overview

CloudFolio is a cloud-based portfolio website designed to demonstrate Azure infrastructure deployment, application hosting, CI/CD automation, and application availability monitoring.

The project combines Microsoft Azure services with open-source monitoring tools to provide a practical cloud deployment and monitoring solution.

## Project Objectives

- Build and host a responsive portfolio website.
- Deploy cloud infrastructure using Azure Bicep.
- Develop a Python Azure Functions backend for contact submissions.
- Store contact submissions in Azure Blob Storage.
- Automate project validation using GitHub Actions.
- Monitor website availability and response time using Prometheus, Grafana, and Blackbox Exporter.

## Technologies Used

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Azure Functions |
| Cloud Platform | Microsoft Azure |
| Infrastructure as Code | Azure Bicep |
| Storage | Azure Blob Storage |
| Hosting | Azure Static Web Apps |
| CI/CD | GitHub Actions |
| Monitoring | Prometheus, Grafana |
| Availability Monitoring | Blackbox Exporter |
| Containers | Docker, Docker Compose |
| Version Control | Git, GitHub |

## Key Features

### Portfolio Website
Responsive portfolio website containing profile, skills, projects, and contact sections.

### Contact Form API
Python Azure Functions backend processes and validates contact form submissions.

### Cloud Infrastructure
Azure Bicep defines the required cloud infrastructure.

### Automated Validation
GitHub Actions validates project files and builds the Bicep template.

### Application Monitoring
Prometheus collects monitoring metrics, Blackbox Exporter checks website availability and response time, and Grafana displays monitoring dashboards.

## Monitoring Metrics

- `probe_success` – Website availability status.
- `probe_duration_seconds` – Website response time.
- `up` – Monitoring target health.

## Local Monitoring Setup

Start monitoring services:

```powershell
docker compose -f docker-compose.monitoring.yml up -d
```

Access the services:

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- Blackbox Exporter: http://localhost:9115

**Current monitoring target:** Local portfolio website running through VS Code Live Server.

## Project Structure

```text
CloudFolio-Azure/
├── .github/
│   └── workflows/
│       └── ci.yml
├── assets/
├── backend/
│   ├── function_app.py
│   ├── host.json
│   └── requirements.txt
├── infrastructure/
│   ├── main.bicep
│   ├── main.json
│   └── main.parameters.json
├── monitoring/
│   ├── blackbox/
│   │   └── blackbox.yml
│   ├── grafana/
│   └── prometheus/
│       └── prometheus.yml
├── docker-compose.monitoring.yml
├── index.html
├── script.js
├── style.css
├── .gitignore
└── README.md
```

## Project Status

- Local portfolio website: Completed.
- Python Azure Functions backend: Local implementation completed.
- GitHub Actions validation: Completed.
- Prometheus and Grafana setup: Completed locally.
- Blackbox website monitoring: Completed locally.
- Azure deployment and cloud integration: Pending.

## Future Scope

- Deploy the application to Azure.
- Connect the deployed website to the monitoring system.
- Integrate Azure Blob Storage with the contact form backend.

## Author

Shana Jasmin

BCA Graduate | Cloud Computing Enthusiast