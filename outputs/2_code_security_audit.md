# Defensive Security & Architecture Audit (`inputs/2_fastapi_audit_sample.py`)

## Architecture Summary
The audited module (`fastapi/security/oauth2.py`) implements OAuth2 dependency classes (`OAuth2PasswordRequestForm`, `OAuth2PasswordRequestFormStrict`, `OAuth2`, `OAuth2PasswordBearer`, `OAuth2AuthorizationCodeBearer`) inheriting from `SecurityBase`. It parses form-encoded credentials and `Authorization: Bearer <token>` headers using Starlette's `HTTPConnection` and `get_authorization_scheme_param`.

## Findings & CWE Mapping

| ID | Severity | CWE | Location | Finding & Evidence | Suggested Remediation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **AUD-01** | **Medium** | CWE-209 | `OAuth2PasswordBearer.__call__` | Raises `HTTPException(status_code=HTTP_401_UNAUTHORIZED, detail="Not authenticated", headers={"WWW-Authenticate": "Bearer"})` when `auto_error=True`. Downstream apps that wrap or log raw exception details must ensure credential headers are redacted. | Keep `detail` generic and strip `Authorization` headers in exception middleware. |
| **AUD-02** | **Medium** | CWE-20 | `OAuth2PasswordRequestForm.__init__` | Accepts arbitrary `scope` strings split by whitespace (`scope.split()`). Applications must validate requested scopes against an allowlist rather than trusting client-supplied scope tokens. | Enforce strict server-side scope allowlist validation in login route handlers. |
| **AUD-03** | **Low** | CWE-522 | `OAuth2PasswordRequestForm` | OAuth2 password flow transmits `username` and `password` in `application/x-www-form-urlencoded` form bodies; safe only over TLS (`https://`). | Enforce HTTPS redirect / HSTS at reverse-proxy layer in production deployments. |
| **AUD-04** | **Low** | CWE-287 | `OAuth2PasswordBearer` | Extracts and returns the raw bearer token string without signature, expiry, or audience verification (by design, as a transport extractor). | Pair with cryptographic JWT/opaque token verification in the application dependency. |

