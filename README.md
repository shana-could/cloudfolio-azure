# CloudFolio - Azure Portfolio Deployment and Application Monitoring

## Project Overview

CloudFolio is a cloud-based portfolio website designed to demonstrate Azure infrastructure deployment, application hosting, CI/CD automation, and application availability monitoring.

The project combines Azure cloud services with open-source monitoring tools to provide a simple and practical cloud deployment solution.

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
Azure Bicep provisions the required cloud infrastructure.

### Automated Validation
GitHub Actions validates project files and builds the Bicep template.

### Application Monitoring
Prometheus collects monitoring metrics, while Blackbox Exporter checks website availability and response time. Grafana displays the results through dashboards.

## Monitoring Metrics

- `probe_success` - Website availability status.
- `probe_duration_seconds` - Website response time.
- `up` - Prometheus target health.

## Local Monitoring Setup

Start the monitoring services:

```powershell
docker compose -f docker-compose.monitoring.yml up -d
```

Access the services:

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- Blackbox Exporter: http://localhost:9115

## Project Structure

```text
CloudFolio-Azure/
|-- assets/
|-- backend/
|-- infrastructure/
|-- monitoring/
|   |-- prometheus/
|   |-- blackbox/
|-- .github/
|   |-- workflows/
|-- index.html
|-- style.css
|-- script.js
|-- docker-compose.monitoring.yml
|-- README.md
```

## Project Status

Local website development, backend functionality, GitHub Actions validation, and local monitoring setup have been completed.

Azure deployment and cloud integration are pending.

## Future Scope

- Deploy the application to Azure.
- Connect the deployed website to the monitoring system.
- Integrate Azure Blob Storage with the contact form backend.

## Author

Shana Jasmin

BCA Graduate | Cloud Computing Enthusiast