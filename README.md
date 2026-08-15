# FlytBase GTM Intelligence Platform

> AI-powered Customer Success intelligence system built for the FlytBase Hackathon.

## 🚀 Overview

Customer Success teams often have customer information scattered across CRM records, transcripts, support tickets, renewal documents, emails, internal notes, and product usage data.

The CRM health status alone may not reflect the customer's actual situation.

**FlytBase GTM Intelligence** connects to the provided FlytBase MCP data source, persists the Book of Business in PostgreSQL, analyzes customer evidence using Google Gemini, and converts that evidence into explainable, actionable account intelligence.

The system helps Customer Success teams answer:

- Which accounts need attention?
- Why is an account healthy or at risk?
- What evidence supports that conclusion?
- What should the CSM do next?
- What opportunities or risks are emerging?

---

## 🎯 Problem

Customer Success teams need to continuously understand customer health across multiple information sources.

Important signals can be buried inside:

- Customer call transcripts
- Support tickets
- Renewal information
- Emails
- Internal notes
- Account metadata
- Product usage history

A CRM may still show an account as **Healthy** even when new evidence indicates an emerging risk.

The goal of this project is to turn those scattered signals into a single, evidence-grounded intelligence layer.

---

## 💡 Solution

The platform follows an evidence-first intelligence pipeline:

```text
FlytBase MCP
      ↓
Data Ingestion
      ↓
PostgreSQL Persistence
      ↓
Document Change Detection
      ↓
Gemini Evidence Extraction
      ↓
Evidence Grounding & Validation
      ↓
Account Reasoning
      ↓
Account Intelligence
      ↓
Streamlit Dashboard
