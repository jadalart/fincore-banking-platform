# FinCore Banking Platform – API Standards

## 1. API Design Principles

All microservices must follow consistent REST API design principles.

- Use RESTful resource-based endpoints.
- Use JSON for request and response payloads.
- Use HTTPS in deployed environments.
- Maintain backward compatibility wherever possible.
- Document APIs using OpenAPI 3.1.

## 2. API Versioning

All externally exposed APIs must use URL-based versioning.

**Standard format:**

`/api/v1/{resource}`

Example:

`/api/v1/accounts`

Breaking changes must be introduced through a new API version.

## 3. HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve resources |
| POST | Create resources or initiate operations |
| PUT | Replace an existing resource |
| PATCH | Partially update a resource |
| DELETE | Delete a resource where permitted |

## 4. HTTP Status Codes

| Status | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 202 | Accepted for asynchronous processing |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Resource Not Found |
| 409 | Conflict |
| 422 | Validation Error |
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 502 | Bad Gateway |
| 503 | Service Unavailable |

## 5. Standard Response Format

Successful response example:

```json
{
  "data": {
    "id": "resource-123",
    "status": "ACTIVE"
  },
  "meta": {
    "request_id": "request-123"
  }
}
```

Error response example:

```json
{
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "message": "Requested resource was not found"
  },
  "meta": {
    "request_id": "request-123"
  }
}
```

Never expose stack traces, secrets or sensitive internal information in API responses.

## 6. Naming Conventions

- Use lowercase resource names.
- Use plural nouns for collections.
- Separate words using hyphens when required.
- Use consistent field naming conventions.
- Use UUIDs for resource identifiers where appropriate.

Examples:

- `/api/v1/customers`
- `/api/v1/accounts`
- `/api/v1/transfers`
- `/api/v1/transactions`

## 7. Pagination

Collection endpoints should support pagination.

Example:

`GET /api/v1/transactions?page=1&limit=20`

Responses should include pagination metadata such as:

- page
- limit
- total
- total_pages

## 8. Security Standards

- JWT-based authentication and authorization.
- Role-based access control where required.
- Validate all incoming requests.
- Never log passwords, tokens or sensitive customer information.
- Apply rate limiting through Kong API Gateway.
- Use TLS for deployed service communication.

## 9. Reliability Standards

- Apply connection and request timeouts.
- Use controlled retry policies.
- Avoid retrying non-idempotent operations blindly.
- Use idempotency keys for operations such as transfer requests.
- Provide health and readiness endpoints.
- Return consistent error responses.

## 10. Observability Standards

Every API request should support correlation through a request ID.

Applications should produce structured logs and expose metrics for monitoring.

## 11. Documentation Standards

Each microservice must maintain its own OpenAPI specification.

Specifications will be stored under:

`docs/api-contracts/`

## 12. Status

**Common API standards established for FinCore microservices.**
