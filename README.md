# FlytBase GTM Intelligence Platform

> AI-powered Customer Success intelligence system built for the FlytBase Hackathon.

## 🚀 Overview

Customer Success teams often have customer information scattered across CRM records, transcripts, support tickets, renewal documents, emails, internal notes, and product usage data.

The CRM health status alone may not reflect the customer's actual situation.

**FlytBase GTM Intelligence** connects to the provided FlytBase MCP, persists the Book of Business in PostgreSQL, analyzes customer evidence using Google Gemini, and converts that evidence into explainable, actionable account intelligence.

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
```

## 🧠 Key Features

### 1. FlytBase MCP Integration
The system connects to the provided FlytBase MCP endpoint and consumes structured customer data through MCP tools.
The integration retrieves:
- Account metadata
- Account documents
- Document contents
- Product usage history
- Customer Success source data
- Solutions Engineering dataset access

### 2. Persistent Customer Data Layer
Retrieved data is persisted in PostgreSQL.
The database stores:
- Accounts
- Documents
- Document content
- Usage records
- Source metadata
- Content hashes

This provides a persistent foundation for downstream intelligence.

### 3. Document Change Detection
Documents are hashed using SHA-256.
During synchronization, the system determines whether a document is:
- New
- Changed
- Unchanged
- Removed

This prevents unnecessary reprocessing of documents that have not changed.

### 4. Evidence Extraction with Gemini
Google Gemini analyzes customer documents and extracts structured evidence.
Evidence can represent signals such as:
- Risk
- Renewal
- Opportunity
- Stakeholder
- Sentiment
- Product
- Support
- Relationship
- Commitment
- Commercial signals
- Competitive signals

Each evidence item contains:
- Claim
- Signal
- Severity
- Supporting text
- Confidence
- Source document
- Source date
- Source type

### 5. Evidence Grounding
The system does not blindly trust an LLM-generated claim.
Supporting text is checked against the original customer documents.
The system attempts to locate the supporting text in the stored source material before accepting it as usable evidence.
This provides a source-grounded intelligence layer rather than an unsupported AI summary.

### 6. Account Reasoning
Evidence is passed into an account reasoning layer that produces structured account intelligence:
- AI health
- Health reason
- Renewal status
- Top risks
- Opportunities
- Recommended next actions
- Stakeholder summary
- Usage summary

This separates evidence extraction from business reasoning.

### 7. Portfolio Intelligence
The system processes the available Book of Business and produces account-level intelligence.
Current processed portfolio:
- 14 accounts
- $222,226 total ARR

### 8. Interactive Streamlit Dashboard
The deployed dashboard provides:
- Portfolio KPIs
- Priority account list
- AI health
- CRM health
- ARR
- Lifecycle stage
- Account-level risks
- Opportunities
- Recommended actions
- Stakeholder information
- Renewal status
- Evidence and source grounding
- Account explanation / question interface

---

## 🔎 Example: Northline Grid Authority

One of the key demonstrations is the difference between CRM state and evidence-derived intelligence.

**CRM Health**
↓
Healthy

**AI Health**
↓
At Risk

The system identifies an active hardware and security sourcing risk from the customer's source documents.

The dashboard exposes:
Risk
↓
Reason
↓
Supporting evidence
↓
Source document
↓
Recommended action

This demonstrates the core value of the system:
The AI does not simply replace the CRM health field. It explains when the underlying customer evidence tells a different story.

---

## 🏗️ Architecture

```text
┌─────────────────────┐
│    FlytBase MCP     │
│ Customer Data Tools │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Data Ingestion    │
│ Account / Docs /    │
│Usage Synchronization│
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│     PostgreSQL      │
│   Persistent Data   │
│  + SHA-256 Hashes   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Gemini Evidence   │
│     Extraction      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Evidence Grounding  │
│    & Validation     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Account Reasoner   │
│  Health / Risks /   │
│  Actions / Renewal  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Streamlit Dashboard │
└─────────────────────┘
```

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Data Source | FlytBase MCP |
| Backend | Python |
| Database | PostgreSQL / Supabase |
| AI | Google Gemini |
| Validation | Pydantic + custom evidence grounding |
| Dashboard | Streamlit |
| Data Processing | Pandas |
| API Communication | MCP Streamable HTTP |
| Deployment | Streamlit Community Cloud |
| Version Control | GitHub |

---

## 📁 Project Structure

```text
FLytBase_Hackathon/
│
├── app.py
│
├── backend/
│   ├── database/
│   ├── intelligence/
│   └── ...
│
├── data/
│   └── account_intelligence.json
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Local Setup

1. **Clone the repository**
   ```powershell
   git clone https://github.com/GitROG09/FLytBase_Hackathon.git
   cd FLytBase_Hackathon
   ```
2. **Create a virtual environment**
   Windows:
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```
4. **Configure environment variables**
   Create a `.env` file for local development.
   Do not commit API keys or database credentials to GitHub.
   Required credentials include the Gemini API key and PostgreSQL connection information used by the backend.
5. **Initialize the database**
   ```powershell
   python -m backend.database.init_db
   ```
6. **Run the Streamlit dashboard**
   ```powershell
   python -m streamlit run app.py
   ```

---

## 🌐 Live Demo

- **Live Application**: [https://flytbasehackathon-gv3dqwhtpgqn2ie763iy86.streamlit.app/](https://flytbasehackathon-gv3dqwhtpgqn2ie763iy86.streamlit.app/)
- **GitHub Repository**: [https://github.com/GitROG09/FLytBase_Hackathon](https://github.com/GitROG09/FLytBase_Hackathon?utm_source=chatgpt.com)

---

## 🔐 Security

Secrets are intentionally excluded from the repository.
Do not commit:
- `.env`
- `.streamlit/secrets.toml`
- API keys
- Database passwords
- Authorization tokens

Use environment variables or deployment secrets for credentials.

---

## 📊 Validation

The implementation was tested incrementally through:
- MCP connectivity
- MCP tool discovery
- Account retrieval
- Document inventory retrieval
- Document content retrieval
- Usage retrieval
- PostgreSQL schema creation
- Account persistence
- Document persistence
- Usage persistence
- SHA-256 content hashing
- Document change detection
- Evidence schema validation
- Evidence grounding
- Gemini connectivity
- Real Gemini evidence extraction
- Account reasoning
- Batch account intelligence generation
- Streamlit dashboard rendering
- Live deployment

Final batch processing successfully generated intelligence for:
**14 accounts**

The resulting intelligence is consumed by the deployed dashboard.

---

## 🔄 Data Synchronization

The backend supports synchronization of customer information from the FlytBase MCP.
The synchronization process:
- Fetches account metadata.
- Fetches available account documents.
- Retrieves document content.
- Calculates SHA-256 content hashes.
- Compares hashes with persisted records.
- Detects new, changed, unchanged, and removed documents.
- Synchronizes usage records.
- Makes updated data available for downstream intelligence processing.

This allows the intelligence pipeline to work from a persistent and traceable data layer.

---

## 🧩 Intelligence Pipeline

The intelligence layer is intentionally separated into multiple stages.

**Stage 1 — Evidence Extraction**
Gemini extracts factual signals from customer source documents.

**Stage 2 — Evidence Grounding**
Supporting text is checked against the source material.

**Stage 3 — Account Reasoning**
Structured evidence is converted into:
- Health
- Risks
- Opportunities
- Renewal status
- Recommended actions
- Stakeholder insights

**Stage 4 — Presentation**
The resulting intelligence is presented through the Streamlit dashboard.

This separation makes the system easier to validate, debug, and extend.

---

## 📌 Why Evidence Grounding Matters

A conventional LLM workflow might look like:
`Documents` → `LLM` → `Summary`

Our workflow is:
`Documents` → `Structured Evidence` → `Grounding` → `Reasoning` → `Actionable Intelligence`

The second approach makes it easier for a Customer Success manager to verify why an account was classified as requiring attention.

---

## 🚧 Current Limitations

The current hackathon implementation focuses on demonstrating the core intelligence workflow.
Some areas can be further developed for production use:
- Continuous background synchronization
- More advanced health scoring
- Usage trend analysis
- Automated renewal forecasting
- Semantic retrieval across historical documents
- Persistent storage of generated intelligence
- CSM task creation
- Slack / email notifications
- Role-based access control
- More advanced portfolio-level analytics

---

## 🔮 Future Scope

A production version could evolve into a proactive Customer Success intelligence platform capable of:

```text
New Customer Signal
      ↓
Automatic Detection
      ↓
Evidence Validation
      ↓
Health Recalculation
      ↓
Risk / Opportunity Detection
      ↓
CSM Recommendation
      ↓
Task / Alert
```

This would allow Customer Success teams to move from reactive account management toward proactive, evidence-driven engagement.

---

## 🏆 Hackathon Track

**Customer Success**
The project focuses on transforming fragmented customer information into explainable, actionable Customer Success intelligence.

---

## 👥 Built for the FlytBase Hackathon

This project was developed as a hackathon solution using the provided FlytBase MCP customer data infrastructure and Google Gemini-powered evidence analysis.

---

## 🔗 Links

- **GitHub**: [https://github.com/GitROG09/FLytBase_Hackathon](https://github.com/GitROG09/FLytBase_Hackathon?utm_source=chatgpt.com)
- **Live Demo**: [https://flytbasehackathon-gv3dqwhtpgqn2ie763iy86.streamlit.app/](https://flytbasehackathon-gv3dqwhtpgqn2ie763iy86.streamlit.app/)
