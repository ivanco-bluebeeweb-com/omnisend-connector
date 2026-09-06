# Omnisend Connector — Authentication & Credentials Standard

## Authentication Scheme
- **Primary Method:** API Key passed in custom HTTP header `X-API-KEY`.
- **Key Retrieval:** Generated in Omnisend Store Settings > Integrations & API > API Keys.
- **Key Scopes:** Requires permissions for Contacts, Campaigns, and Automations.

## Security & Storage
- Stored securely in Imperal connection vault.
- Sanitized in all error traces and diagnostic outputs (`_sanitize_msg`).
- Strict isolation per tenant via `connection_id`.
