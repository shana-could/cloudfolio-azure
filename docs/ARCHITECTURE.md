# CloudFolio Architecture



## Overview



CloudFolio is a cloud-hosted portfolio application demonstrating Azure hosting, serverless backend development, cloud storage, containerization, Kubernetes, CI validation, and monitoring.



## Azure-hosted architecture



```text

Internet User

&#x20;    |

&#x20;    v

Azure Static Web Apps

&#x20;    |

&#x20;    v

Portfolio Frontend

&#x20;    |

&#x20;    v

Azure Functions API

&#x20;    |

&#x20;    v

Azure Blob Storage

&#x20;    |

&#x20;    v

Private contact-messages container

```



## Local development and DevOps architecture



```text

Developer

&#x20;   |

&#x20;   v

GitHub Repository

&#x20;   |

&#x20;   v

GitHub Actions CI

&#x20;   |

&#x20;   +---- Python validation and pytest

&#x20;   +---- Bicep build validation

&#x20;   +---- Frontend Docker build

&#x20;   +---- Backend Docker build

&#x20;   |

&#x20;   v

Docker Images

&#x20;   |

&#x20;   v

Minikube Kubernetes Cluster

&#x20;   |

&#x20;   +---- Frontend Deployment

&#x20;   +---- Backend Deployment

&#x20;   |

&#x20;   v

Prometheus and Blackbox Exporter

&#x20;   |

&#x20;   v

Grafana Dashboards

```



## Main components



| Component | Responsibility |

|---|---|

| Azure Static Web Apps | Hosts the public portfolio |

| Azure Functions | Handles backend API requests |

| Azure Blob Storage | Stores contact submissions |

| Docker | Packages frontend and backend |

| Kubernetes / Minikube | Runs local application deployments |

| Kustomize | Organizes Kubernetes manifests |

| GitHub Actions | Performs automated CI validation |

| Prometheus | Collects monitoring metrics |

| Blackbox Exporter | Checks website availability |

| Grafana | Displays monitoring dashboards |

| Azure Bicep | References existing Azure resources |



## Deployment boundaries



The public website and backend are deployed on Azure. Kubernetes and the Prometheus/Grafana monitoring stack are demonstrated locally using Minikube and Docker.



The local Kubernetes cluster is not Azure Kubernetes Service (AKS). The Bicep template is an existing-resource reference template and does not provision infrastructure.



## Monitoring limitation



The Blackbox Exporter currently probes `host.docker.internal:8088`. The Kubernetes frontend port-forward must remain active for this probe to succeed.

