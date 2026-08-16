# Think9 Brain

## Agentic Institutional Intelligence Layer for 30+ Brands

Think9 Brain is an AI-powered institutional intelligence prototype designed to help Think9's 30+ consumer brands convert scattered organizational knowledge into evidence-backed business intelligence.

The system combines semantic retrieval, intent classification, Gemini-powered reasoning, conflict detection, and human-in-the-loop review to improve decision velocity and institutional memory.



## Live Prototype:
https://think9-brain-obtv37ehwwiqhlou8uirhh.streamlit.app/

## Problem

As Think9 scales multiple brands, important knowledge becomes fragmented across product reports, customer feedback, marketing reports, meeting notes, SOPs, playbooks, vendor documents, and operational reports.

This causes:

- Slow information retrieval
- Repeated research
- Loss of institutional memory
- Inconsistent decision-making
- Slower execution
- Difficulty reusing learnings across brands


## Solution

Think9 Brain creates a centralized intelligence layer where teams can ask business questions in natural language and receive relevant evidence, analysis, recommendations, and conflict warnings.

```text
User Question
      |
      v
Intent Agent
      |
      v
Semantic Retrieval
      |
      v
Relevant Evidence
      |
      v
Gemini Reasoning
      |
      v
Conflict Detection
      |
      v
Action Recommendations
      |
      v
Human Review
      |
      v
Business Decision
```

## Key Agents

### Intent Agent
Identifies the type of business question:

- Root Cause Analysis
- Action Recommendation
- Customer Intelligence
- Marketing Intelligence
- General Knowledge

### Research / Retrieval Agent
Uses Sentence Transformers and semantic similarity to retrieve the most relevant organizational documents.

### Decision / Insight Agent
Uses the Gemini API to analyze retrieved evidence and generate business insights and recommended actions.

### Conflict Detection Agent
Checks information from multiple sources for possible contradictions, inconsistent numbers, dates, or claims.

### Human-in-the-Loop
High-impact recommendations are reviewed by the relevant brand or team owner before execution.

## Prototype

The prototype uses synthetic Brand A data:

```text
data/
├── brand_a_launch.txt
├── brand_a_feedback.txt
└── brand_a_marketing.txt
```

Example question:

> Why did Brand A's product launch underperform?

The system retrieves information from launch, customer feedback, and marketing reports.

Example signals include:

- Inventory arrived 8 days late
- Packaging leakage was the most frequent complaint
- CTR was below target
- Conversion rate was below target
- Repeat purchases were lower than expected

The system then generates potential actions such as improving packaging quality, inventory planning, marketing creatives, customer proof, and post-purchase engagement.

## Why This Matters for Think9

The long-term goal is to make learning from one brand reusable across the entire portfolio.

```text
Brand A Learning
       |
       v
Central Think9 Knowledge
       |
       v
Brand B / C / D / ... / 30
       |
       v
Avoid Repeated Mistakes
```

This creates a centralized institutional memory layer for Think9's 30+ brands.

## Architecture

```text
Think9 Brands
      |
      v
Knowledge Sources
      |
      v
Data Ingestion
      |
      v
Embeddings + Retrieval
      |
      v
Agent Orchestrator
      |
      +-- Intent Agent
      +-- Research Agent
      +-- Decision Agent
      +-- Conflict Agent
      +-- Action Agent
      |
      v
Human Approval
      |
      v
Business Action
      |
      v
Knowledge Update
```

## Technology Stack

### Current Prototype

- Python
- Streamlit
- Sentence Transformers
- all-MiniLM-L6-v2
- NumPy
- Scikit-learn
- Google Gemini API
- python-dotenv

### Proposed Production Stack

- FastAPI
- Vector Database
- PostgreSQL
- Object Storage
- Docker
- Cloud Infrastructure
- Role-Based Access Control
- Audit Logs

## 30-Day MVP Roadmap

**Week 1 — Data Foundation**

Build document ingestion, metadata structure, pilot knowledge base, and access controls.

**Week 2 — Knowledge Layer**

Implement document processing, embeddings, semantic retrieval, source attribution, and brand filtering.

**Week 3 — Agent Layer**

Implement intent, research, decision, conflict, insight, and action agents with human approval.

**Week 4 — Pilot**

Deploy with 1–2 brands, measure retrieval quality and decision speed, collect feedback, and iterate.

## Evaluation Metrics

### AI Metrics

- Retrieval relevance
- Evidence grounding
- Answer accuracy
- Conflict detection accuracy
- Recommendation quality
- Hallucination rate

### Business Metrics

- Information search time
- Decision turnaround time
- Repeated research reduction
- Cross-brand knowledge reuse
- Recommendation acceptance
- User adoption

## Future Scope

- Support all 30+ brands
- Continuous knowledge ingestion
- Brand-aware retrieval
- Knowledge graph
- Decision memory
- Automated alerts
- Cross-brand pattern detection
- Enterprise authentication
- Role-based access control

## Limitations

This is a prototype using synthetic Brand A data and local text files.

Production deployment would require:

- Enterprise data connectors
- Authentication
- Access control
- Persistent storage
- Production-scale infrastructure
- Continuous evaluation

## Project Structure

```text
Think9-Brain/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── data/
    ├── brand_a_launch.txt
    ├── brand_a_feedback.txt
    └── brand_a_marketing.txt
```

## Run Locally

```bash
git clone https://github.com/honey616/Think9-Brain.git
cd Think9-Brain
pip install -r requirements.txt
python -m streamlit run app.py
```

Configure the Gemini API key using `.env` locally or Streamlit Secrets when deployed.

## Vision

```text
Information
     |
     v
Knowledge
     |
     v
Intelligence
     |
     v
Decision
     |
     v
Action
     |
     v
Learning
     |
     v
Better Future Decisions
```

Think9 Brain aims to help Think9 become an AI-native organization where knowledge and learning continuously improve execution across the entire brand portfolio.

## Think9 AI & Intelligence Challenge

**Project:** Think9 Brain

**Track:** Decision Velocity & Institutional Memory

**Type:** Agentic AI / RAG / Institutional Intelligence Prototype

**Prepared by:** Honey Upadhyay
