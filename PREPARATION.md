# Omnisend Connector — Preparation

## Product Scope
Build a comprehensive Imperal connector for **Omnisend** under category **C30. Email Marketing & Newsletter**. The integration interfaces directly with the official **Omnisend REST API v3** (`https://api.omnisend.com/v3`), providing full coverage across ecommerce customer contacts, broadcast campaigns, audience segments, automated workflows, templates, and deliverability health audits.

## Official API Specifications
- **API Architecture:** RESTful JSON API v3
- **Base URL:** `https://api.omnisend.com/v3`
- **Core Endpoints:**
  - `GET /campaigns` — list marketing campaigns with pagination
  - `GET /campaigns/{campaign_id}` — detailed campaign status and metrics
  - `GET /contacts` — list subscribers and ecommerce customer profiles
  - `GET /contacts/{contact_id}` — single contact record
  - `POST /contacts` — create or upsert customer contact
  - `DELETE /contacts/{contact_id}` — delete contact
  - `GET /segments` — dynamic audience segments
  - `GET /templates` — reusable email layout templates
  - `GET /events` — custom e-commerce and automation events
- **Authentication Model:** Header-based API Key via `X-API-KEY: <api_key>`
- **Mandatory Requirements:**
  - Strict error classification: HTTP 429 rate limits with Retry-After extraction, HTTP 401/403 differentiation (Standard B8/B10).
  - Sanitization of API keys in error traces and diagnostic payloads (Standard B8).
  - Multi-tenant connection tracking and isolation via `connection_id` (Standard B9).

## Delivery Gates
1. [x] Official API discovery completed with Omnisend REST API v3 specifications.
2. [x] Core resource endpoints and `X-API-KEY` header verified.
3. [x] Five mandatory specification documents authored.
4. [x] Client implemented with B8-B10 compliance, secret redaction, and error mapping.
5. [x] UI sidebar and connection form standardized under `UI_INTERFACE_STANDARD.md`.
6. [x] Syntax, Pydantic schemas, and imports verified.
