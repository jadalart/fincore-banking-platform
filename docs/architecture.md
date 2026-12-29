# FinCore Banking Platform – Architecture

## 1. Project Overview

FinCore Banking Platform is an educational digital banking application developed to practice real-world application development and DevOps engineering.

The platform follows a **Microservices Architecture** with independently developed and deployed backend services.

**Disclaimer:** This is an educational simulation. It does not process real financial transactions or store real customer banking information.

## 2. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React + TypeScript |
| Backend | Python + FastAPI |
| API Gateway | Kong Gateway |
| Database | PostgreSQL |
| Caching | Redis |
| Message Broker | RabbitMQ |
| Containerization | Docker |
| Orchestration | Kubernetes |
| CI | Jenkins + GitHub Actions |
| CD / GitOps | Argo CD |
| Infrastructure as Code | Terraform |
| Configuration Management | Ansible |
| Monitoring | Prometheus + Grafana |
| Logging | Loki |
| Security | Trivy + SonarQube |
| Performance Testing | k6 |

## 3. Microservices

The application consists of the following independent services:

1. **Authentication Service** – User authentication, login and token management.
2. **Customer Service** – Customer profile management.
3. **Account Service** – Account information and balance management.
4. **Transfer Service** – Educational money transfer simulation.
5. **Transaction Service** – Transaction records and history.
6. **Notification Service** – Simulated transaction notifications.

Each service owns its business logic and data. Services must not directly modify another service's database.

## 4. API Gateway

Kong Gateway acts as the single entry point for frontend API requests.

Responsibilities:

- API routing.
- Authentication integration.
- Rate limiting.
- CORS handling.
- Request forwarding.
- Gateway monitoring.

## 5. Communication Architecture

Two communication patterns will be implemented:

### Synchronous Communication

REST APIs will be used when an immediate response is required.

Example: Frontend requests account details through Kong, which routes the request to Account Service.

### Asynchronous Communication

RabbitMQ will be used for event-driven communication.

Example: Transfer Service publishes a transfer event, which can be consumed by Transaction Service and Notification Service.

## 6. Data Architecture

- PostgreSQL provides persistent relational storage.
- Each microservice owns its data and database access.
- Redis provides caching for suitable frequently accessed data.
- RabbitMQ provides asynchronous event delivery.

## 7. Deployment Architecture

Applications will initially run locally using Docker.

Kubernetes will manage:

- Deployments.
- Services.
- ConfigMaps.
- Secrets.
- Health probes.
- Scaling.
- Rolling updates.

## 8. DevOps Strategy

- GitHub: Source code management.
- Jenkins and GitHub Actions: Continuous integration.
- Docker: Container image creation.
- Trivy and SonarQube: Security and code quality.
- Argo CD: GitOps-based deployment.
- Terraform: Infrastructure provisioning.
- Ansible: Configuration automation.
- Prometheus and Grafana: Metrics and dashboards.
- Loki: Centralized logging.
- k6: Performance testing.

## 9. Development Principles

- Independent service development and deployment.
- API contract-based integration.
- Environment-based configuration.
- No hardcoded secrets.
- Automated testing.
- Centralized monitoring and logging.
- Secure communication.
- Git-based version control.

## 10. Project Status

Architecture approved. Implementation will proceed incrementally, beginning with repository and backend service foundations.
