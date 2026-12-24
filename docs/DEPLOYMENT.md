# CloudFolio Deployment Guide



## 1. Prerequisites



Install and configure:



\- Git

\- Docker Desktop

\- Kubernetes CLI (`kubectl`)

\- Minikube

\- Python 3.12

\- Azure CLI

\- Azure Functions Core Tools (for local Functions development)



## 2. Clone the repository



```powershell

git clone https://github.com/shana-could/cloudfolio-azure.git

cd cloudfolio-azure

```



## 3. Build the frontend Docker image



```powershell

docker build -t cloudfolio-frontend:local .

```



Run the frontend:



```powershell

docker run --rm -d --name cloudfolio-frontend-local -p 8080:80 cloudfolio-frontend:local

```



Open `http://localhost:8080`.



## 4. Start the monitoring stack



From the repository root:



```powershell

docker compose -f docker-compose.monitoring.yml up -d

```



Check the containers:



```powershell

docker ps

```



Monitoring interfaces:



\- Prometheus: http://localhost:9090

\- Grafana: http://localhost:3000

\- Blackbox Exporter: http://localhost:9115



The current Compose file contains a local demo Grafana password. Change it and use secure secret management before sharing or exposing Grafana.



## 5. Start the Kubernetes environment



Start Minikube:



```powershell

minikube start --driver=docker

```



Build the application images:



```powershell

docker build -t cloudfolio-website:1.1.0 .

docker build -t cloudfolio-backend:1.0.1 ./backend

```



Load images into Minikube:



```powershell

minikube image load cloudfolio-website:1.1.0

minikube image load cloudfolio-backend:1.0.1

```



Before applying the backend manifest, configure the Kubernetes Secret named `cloudfolio-storage` with the required storage connection-string keys. Use authorized credentials. Never commit secret values to Git.



Apply the manifests:



```powershell

kubectl apply -k .\\kubernetes

```



Check the deployment:



```powershell

kubectl get pods -n cloudfolio

kubectl get services -n cloudfolio

kubectl get deployments -n cloudfolio

```



## 6. Access the Kubernetes application



Run the frontend port-forward in one PowerShell window:



```powershell

kubectl port-forward -n cloudfolio service/cloudfolio-web 8088:80

```



Open:



`http://localhost:8088`



Run the backend port-forward in another PowerShell window:



```powershell

kubectl port-forward -n cloudfolio service/cloudfolio-backend 7073:80

```



Test backend health:



```powershell

Invoke-RestMethod http://localhost:7073/api/health

```



Test the frontend proxy:



```powershell

Invoke-WebRequest http://localhost:8088/api/health -UseBasicParsing

```



Keep the frontend port-forward running while using the current Blackbox monitoring target.



## 7. Validate the Bicep template



```powershell

az bicep build --file .\\infrastructure\\main.bicep

```



The current template references existing Azure resources. It does not provision new resources.



## 8. Run backend tests



Install the project's test dependencies, then run:



```powershell

python -m pytest

```



## 9. Verify the live Azure deployment



Website:



https://black-rock-06cb6ca0f.6.azurestaticapps.net



Backend health endpoint:



https://cloudfolio-api-shana-26-gbf6dwd2frg6fjg3.eastus-01.azurewebsites.net/api/health



## Operational notes



\- The local Kubernetes Functions host has reported an `AzureWebJobsStorage` access health warning, although HTTP health function executions succeeded.

\- Local monitoring is not hosted in Azure.

\- GitHub Actions performs CI validation and image builds; it does not currently perform automatic Azure deployment.

\- Azure Monitor and Log Analytics were not enabled because the required subscription permissions were unavailable.

