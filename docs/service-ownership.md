# FinCore Banking Platform – Microservice Ownership

## 1. Purpose

This document defines the business responsibilities and data ownership boundaries of each microservice in the FinCore Banking Platform.

The platform follows a microservices architecture where each service owns its business logic and data.

## 2. Microservice Responsibilities

### 2.1 Authentication Service
- Handles user authentication and authorization.
- Manages login and token generation.
- Validates JWT tokens and user credentials.
- Manages authentication-related information.

**Data ownership:** User credentials, authentication records and token-related metadata.

### 2.2 Customer Service
- Manages customer profiles.
- Creates and updates customer information.
- Provides customer details to authorized services.
- Maintains customer profile information.

**Data ownership:** Customer personal and profile information.

### 2.3 Account Service
- Creates and manages bank accounts.
- Maintains account status and account details.
- Provides account balance information.
- Validates account-related operations.

**Data ownership:** Account details, account status and account balances.

### 2.4 Transfer Service
- Handles simulated fund transfer requests.
- Validates transfer requests.
- Coordinates debit and credit operations through defined service APIs.
- Publishes transfer-related events to RabbitMQ.

**Data ownership:** Transfer requests, transfer status and transfer workflow records.

### 2.5 Transaction Service
- Maintains transaction history.
- Consumes transaction events from RabbitMQ.
- Provides transaction history APIs.
- Maintains an auditable transaction record.

**Data ownership:** Transaction records and transaction history.

### 2.6 Notification Service
- Processes notification events.
- Handles email or simulated notification delivery.
- Tracks notification delivery status.
- Consumes relevant events from RabbitMQ.

**Data ownership:** Notification records, delivery status and notification preferences.

## 3. Database Ownership Principles

1. Every microservice owns its data.
2. A service must not directly read or modify another service's database tables.
3. Other services must access required information through documented APIs or asynchronous events.
4. Database schema changes must be managed by the owning service.
5. Each service should be independently deployable.

## 4. Communication Principles

### Synchronous Communication
- REST APIs are used when an immediate response is required.
- Kong API Gateway provides the external entry point.
- Internal service-to-service API communication follows defined contracts.

### Asynchronous Communication
- RabbitMQ handles event-driven communication.
- Services publish and consume business events.
- Consumers must support idempotency and safe retry handling.

## 5. Example Transfer Workflow

1. A client submits a transfer request through Kong.
2. Kong routes the request to Transfer Service.
3. Transfer Service validates the request.
4. Transfer Service coordinates the required account operations through Account Service APIs.
5. A successful transfer produces a transfer event.
6. Transaction Service consumes the event and records transaction history.
7. Notification Service consumes the event and processes a notification.

**Important:** This is an educational workflow. We will design safeguards for atomicity, duplicate requests, failures and reconciliation before implementing transfers. No real banking transactions are performed.

## 6. Security Principles

- Services expose only required APIs.
- Authentication and authorization are enforced.
- Sensitive information must not be written to application logs.
- Secrets must be managed outside source code.
- Service-to-service communication must follow defined security policies.

## 7. Future Implementation Standards

Each service will eventually contain:

- `app/` – Application source code
- `tests/` – Automated tests
- `requirements.txt` – Python dependencies
- `Dockerfile` – Container build instructions
- `README.md` – Service-specific documentation

## 8. Status

**Architecture ownership baseline defined.**

Implementation and detailed API contracts will be completed in subsequent tasks.
