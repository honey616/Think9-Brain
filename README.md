Think9 Brain

Agentic Institutional Intelligence Layer for 30+ Brands

Think9 Brain is an AI-powered institutional intelligence prototype designed to help Think9's portfolio of 30+ consumer brands convert scattered organizational knowledge into evidence-backed business intelligence.

The system combines semantic retrieval, intent classification, Gemini-powered reasoning, conflict detection, and human-in-the-loop review to improve decision velocity and institutional memory.

Problem

As Think9 scales multiple consumer brands simultaneously, important organizational knowledge can become fragmented across product launch reports, customer feedback, marketing reports, meeting notes, brand history, SOPs, playbooks, vendor documents, and operational reports.

This fragmentation can lead to:

Slow information retrieval

Repeated research

Loss of institutional memory

Difficulty finding previous decisions

Inconsistent decision-making

Limited reuse of learning across brands

Slower operational execution

The problem is not simply a lack of information. The problem is that useful information is difficult to discover, connect, interpret, and convert into actionable decisions.

Opportunity

Think9 can create a centralized intelligence layer that turns organizational knowledge into reusable business intelligence.

Instead of manually searching through multiple reports, a team member can ask a natural-language business question and receive relevant evidence, business insights, root-cause analysis, recommended actions, conflict warnings, and human-review checkpoints.

The intended transformation is:

Scattered Knowledge
        |
        v
Centralized Intelligence
        |
        v
Evidence-backed Insights
        |
        v
Faster Decisions
        |
        v
Faster Execution
        |
        v
Reusable Organizational Learning

Proposed Solution

Think9 Brain

Think9 Brain is an agentic institutional intelligence layer designed to sit above the knowledge generated across Think9's brands.

Instead of functioning as a simple chatbot, Think9 Brain uses specialized agents to understand business questions, retrieve relevant organizational knowledge, analyze evidence, identify potential conflicts, and generate actionable recommendations.

The proposed workflow is:

User Question
      |
      v
Intent Agent
      |
      v
Research / Retrieval Agent
      |
      v
Relevant Organizational Evidence
      |
      v
Decision / Insight Agent
      |
      v
Conflict Detection Agent
      |
      v
Action Recommendations
      |
      v
Human-in-the-Loop Review
      |
      v
Business Decision

The system is designed to move beyond traditional document search.

Traditional Search

Question
   |
   v
Find Document
   |
   v
Read Document
   |
   v
Make Decision

Think9 Brain

Question
   |
   v
Understand Intent
   |
   v
Retrieve Evidence
   |
   v
Analyze Evidence
   |
   v
Compare Sources
   |
   v
Generate Insights
   |
   v
Recommend Actions
   |
   v
Human Review

Agent Architecture

1. Intent Agent

The Intent Agent identifies the type of business question being asked.

The current prototype supports:

Root Cause Analysis

Action Recommendation

Customer Intelligence

Marketing Intelligence

General Knowledge

Example:

Question:
Why did Brand A's product launch underperform?

Detected Intent:
Root Cause Analysis

2. Research / Retrieval Agent

The Research Agent identifies relevant documents from the organizational knowledge base.

The prototype uses:

Sentence Transformers

all-MiniLM-L6-v2

Semantic embeddings

Cosine similarity

NumPy

Scikit-learn

Retrieval workflow:

User Question
      |
      v
Question Embedding
      |
      v
Semantic Similarity
      |
      v
Document Ranking
      |
      v
Top Relevant Evidence

This allows the system to retrieve information based on semantic similarity rather than relying only on exact keyword matches.

3. Decision / Insight Agent

The Decision / Insight Agent is the LLM reasoning layer.

The Gemini API is used to analyze retrieved organizational evidence and generate business-oriented insights.

The agent receives:

User question

Detected intent

Retrieved documents

Relevant organizational evidence

The reasoning layer is designed to:

Use retrieved organizational evidence.

Avoid unsupported claims.

Identify important findings.

Explain root causes when supported by evidence.

Recommend practical actions.

Identify uncertainty.

Surface potential conflicts.

Identify decisions that require human review.

The intended response structure is:

Executive Summary

Key Findings

Evidence

Recommended Actions

Risks or Conflicts

Human Decision Required

4. Conflict Detection Agent

The Conflict Detection Agent compares information retrieved from multiple sources.

It is designed to identify:

Contradictory numbers

Contradictory claims

Different dates

Different explanations

Insufficient evidence

Example:

Report A:
Conversion = 2.1%

Report B:
Conversion = 4.3%

        |
        v

Conflict Detection
        |
        v

Potential Conflict
        |
        v

Human Verification

The system should not invent contradictions when the available evidence is consistent.

5. Human-in-the-Loop

Think9 Brain is designed as a decision-support system rather than an unrestricted autonomous decision-maker.

For high-impact recommendations:

AI Analysis
     |
     v
Retrieved Evidence
     |
     v
Conflict / Risk Check
     |
     v
Brand / Team Owner
     |
     +------> Approve
     |
     +------> Modify
     |
     +------> Reject
     |
     v
Business Action

This keeps accountability with the relevant business team.

Proof of Concept / Prototype

The prototype uses synthetic Brand A data to demonstrate the proposed architecture and workflow.

The synthetic data is illustrative and does not represent actual Think9 internal information.

Current knowledge base:

data/
|
+-- brand_a_launch.txt
+-- brand_a_feedback.txt
+-- brand_a_marketing.txt

The prototype demonstrates:

Natural-language business questions

Intent classification

Semantic document retrieval

LLM-based analysis

Evidence display

Conflict-check workflow

Human-in-the-loop review

Example Business Scenario

User Question

Why did Brand A's product launch underperform?

The system uses the Brand A knowledge base to retrieve relevant launch, customer feedback, and marketing information.

Product Launch Evidence

Brand A launched a new skincare product in June 2026.

The report contains:

Target sales: 10,000 units
Actual sales: 7,800 units
Approximate underperformance: 22%

Major issues identified:

Inventory arrived 8 days later than planned.

Customer complaints about packaging leakage increased.

Marketing conversion was below expectations.

Repeat purchases were lower than expected.

Recommended areas of action:

Improve packaging quality

Improve inventory planning

Improve post-purchase engagement

Customer Feedback Evidence

The customer feedback report identifies recurring complaints:

Packaging leakage

Difficulty opening the product

Product delivery delays

Positive feedback includes:

Customers liked the product fragrance.

Customers liked the product texture.

The most frequently reported negative issue was packaging leakage.

Recommended action:

Improve packaging durability.

Perform quality checks before dispatch.

Marketing Evidence

The marketing report contains:

Target CTR: 2.5%
Actual CTR: 1.2%

Target Conversion Rate: 4%
Actual Conversion Rate: 2.1%

The campaign generated strong impressions but relatively weak conversions.

Possible reasons identified in the report:

Creative-message mismatch

Weak product differentiation

Limited trust signals

Recommended actions:

Test multiple creatives.

Emphasize product benefits.

Add customer proof.

Example End-to-End Workflow

For the question:

Why did Brand A's product launch underperform?

the proposed workflow is:

Step 1
Intent Detection
        |
        v
Root Cause Analysis

Step 2
Semantic Retrieval
        |
        v
Launch + Feedback + Marketing Reports

Step 3
Evidence Synthesis
        |
        v
Gemini Reasoning Layer

Step 4
Conflict Detection
        |
        v
Cross-document comparison

Step 5
Recommendation
        |
        v
Evidence-backed actions

Step 6
Human Review
        |
        v
Brand / Team Owner

Example Business Insight

Based on the synthetic Brand A knowledge base, the launch underperformance can be investigated through several signals:

Inventory arrived 8 days later than planned.

Packaging leakage was the most frequently reported customer complaint.

Marketing CTR was below target.

Marketing conversion was below target.

Repeat purchases were lower than expected.

The marketing report identified possible creative-message mismatch, weak product differentiation, and limited trust signals.

Potential actions include:

Improve packaging durability.

Add packaging quality checks before dispatch.

Improve inventory planning.

Test multiple marketing creatives.

Strengthen product differentiation.

Add customer proof and trust signals.

Improve post-purchase engagement.

These recommendations are based on the synthetic prototype data and should be reviewed by the relevant business team before execution.

Cross-Brand Intelligence

The current prototype demonstrates the workflow using Brand A.

The proposed production system is designed to support Think9's 30+ brands through a centralized knowledge layer.

Brand A -----+
Brand B -----+
Brand C -----+
Brand D -----+
Brand E -----+----> Central Think9 Knowledge Layer
   ...       |
Brand 30 ---+

Each piece of organizational knowledge can be associated with metadata such as:

brand_id
document_type
department
date
source
access_level

This enables:

Brand-specific intelligence

Portfolio-wide learning

Controlled access to organizational knowledge

Reuse of previous decisions and learnings

Cross-Brand Learning

Suppose Brand A experiences repeated packaging leakage.

The system can identify the issue and store the relevant learning.

Later, Brand B is preparing to launch a similar product.

Think9 Brain can surface relevant previous learning as a preventive recommendation.

Brand A
Packaging Problem
      |
      v
Root Cause / Resolution
      |
      v
Central Knowledge Layer
      |
      v
Brand B Launch Planning
      |
      v
Preventive Recommendation

This creates a portfolio-level learning loop:

One Brand's Learning
        |
        v
Central Intelligence
        |
        v
Other Brands
        |
        v
Avoid Repeated Mistakes

This is the core institutional-memory opportunity.

System Architecture

Prototype Architecture

                    User Question
                          |
                          v
                   Intent Agent
                          |
                          v
              Semantic Retrieval Layer
                          |
                          v
                Knowledge Documents
                          |
                          v
              Gemini Reasoning Layer
                          |
                  +-------+-------+
                  |               |
                  v               v
            Insight Output   Conflict Agent
                  |               |
                  +-------+-------+
                          |
                          v
                Evidence-backed Answer
                          |
                          v
                 Human-in-the-Loop

Proposed Production Architecture

                    Think9 Brands
                         |
        +----------------+----------------+
        |                |                |
     Meetings         Reports        Feedback
        |                |                |
     SOPs /           Product        Vendor Data
    Playbooks         History          / PDFs
        |                |                |
        +----------------+----------------+
                         |
                         v
                 Data Ingestion Layer
                         |
                         v
                Document Processing
                         |
                         v
              Metadata + Embeddings
                         |
                         v
               Central Knowledge Layer
                         |
                         v
                Agent Orchestrator
                         |
       +---------+-------+--------+---------+
       |         |                |         |
       v         v                v         v
   Research   Decision       Conflict    Insight
    Agent      Agent          Agent       Agent
       |         |                |         |
       +---------+----------------+---------+
                         |
                         v
                    Action Agent
                         |
                         v
                  Human Approval
                         |
                         v
                   Business Action
                         |
                         v
                  Knowledge Update

Data Sources

Potential production data sources include:

Meeting notes

Product reports

Marketing reports

Customer feedback

SOPs

Legal playbooks

Brand histories

Vendor documents

Operational reports

The current prototype uses local text documents to demonstrate the workflow.

Technology Stack

Current Prototype

Python

Streamlit

Sentence Transformers

all-MiniLM-L6-v2

NumPy

Scikit-learn

Cosine Similarity

Google Gemini API

python-dotenv

Local text documents

Proposed Production Stack

Application

Python

FastAPI

Streamlit or React

AI

Enterprise LLM

Embedding model

Agent orchestration layer

Knowledge Layer

Vector database

PostgreSQL

Object storage

Infrastructure

Docker

Cloud deployment

Monitoring

Logging

Security

Role-based access control

Brand-level permissions

Access-controlled retrieval

Audit logs

The production components above are proposed extensions and are not claimed as implemented in the current prototype.

30-Day MVP Roadmap

Week 1 — Data Foundation

Goals:

Select pilot brands

Identify internal data sources

Define metadata structure

Define access-control requirements

Build initial document ingestion pipeline

Deliverables:

Data ingestion
Metadata schema
Pilot knowledge base
Access-control design

Week 2 — Knowledge Layer

Goals:

Document parsing

Text chunking

Embedding generation

Semantic retrieval

Source attribution

Brand-level filtering

Deliverables:

Central knowledge layer
Semantic retrieval
Source-aware responses
Brand-aware search

Week 3 — Agent Layer

Goals:

Intent Agent

Research Agent

Decision Agent

Conflict Agent

Insight Agent

Action Agent

Human approval checkpoints

Deliverables:

Agent workflow
Conflict detection
Recommendation generation
Human approval workflow

Week 4 — Pilot

Deploy the MVP with 1–2 pilot brands.

Measure:

Retrieval relevance

Answer quality

Information search time

Decision turnaround time

Recommendation acceptance

User feedback

Cross-brand knowledge reuse

After validation, iterate and expand across the remaining portfolio.

Evaluation Metrics

AI Metrics

Retrieval relevance

Evidence grounding

Answer accuracy

Conflict detection accuracy

Recommendation quality

Hallucination rate

Business Metrics

Reduction in information search time

Reduction in decision turnaround time

Reduction in repeated research

Cross-brand knowledge reuse

Recommendation acceptance rate

User adoption

Baseline measurements should be collected during the pilot before claiming specific business improvements.

Governance & Human Oversight

Because the system is intended to operate on organizational knowledge, production deployment should include:

Role-based access

Brand-level permissions

Source attribution

Human approval for high-impact decisions

Audit logs

Prompt and response monitoring

Evaluation datasets

Data retention policies

The system should not expose information to users who do not have permission to access it.

Prototype Limitations

The current implementation is a prototype and has the following limitations:

Synthetic Brand A data

Local text-file knowledge base

Single-brand UI selection

Basic intent classification

Embedding-based retrieval

Prototype-level conflict detection

No enterprise authentication

No production database

No production-scale document ingestion

No persistent decision history

These limitations define the next stage of the proposed production roadmap.

Future Extensions

Multi-Brand Intelligence

Support all 30+ brands with brand-aware retrieval.

Continuous Knowledge Ingestion

Automatically ingest newly created documents and reports.

Approved Business Connectors

Connect with approved internal business systems and data sources.

Knowledge Graph

Build relationships between:

Brands
Products
Customers
Vendors
Decisions
Problems
Actions
Outcomes

Decision Memory

Store previous decisions and their outcomes.

Automated Alerts

Surface important developments without requiring users to ask questions.

Portfolio-Level Pattern Detection

Identify recurring issues across multiple brands.

Feedback-Driven Improvement

Use human approvals and corrections to improve future recommendations.

Local Setup

Clone Repository

git clone https://github.com/honey616/Think9-Brain.git
cd Think9-Brain

Install Dependencies

pip install -r requirements.txt

Configure Gemini API

Create a .env file in the project root:

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

Never commit .env or expose the API key publicly.

Run Application

python -m streamlit run app.py

Streamlit Cloud Deployment

The prototype can be deployed on Streamlit Cloud.

For Streamlit Cloud, configure the Gemini API key using Streamlit Secrets:

GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"

The API key must not be committed to GitHub.

The deployment architecture is:

GitHub Repository
        |
        v
Streamlit Cloud
        |
        v
Streamlit Application
        |
        +------> Semantic Retrieval
        |
        +------> Gemini API
        |
        v
Business Intelligence Response

Project Structure

Think9-Brain/
|
+-- app.py
+-- requirements.txt
+-- README.md
+-- .gitignore
|
+-- data/
    |
    +-- brand_a_launch.txt
    +-- brand_a_feedback.txt
    +-- brand_a_marketing.txt

Requirements

The current prototype requires:

streamlit
sentence-transformers
scikit-learn
numpy
google-genai
python-dotenv

These dependencies should be listed in requirements.txt.

Vision

The long-term vision for Think9 Brain is not simply to create another chatbot.

It is to create a centralized organizational intelligence layer that continuously converts information into reusable learning.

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
Outcome
     |
     v
Learning
     |
     v
Better Future Decisions

The goal is to help Think9 move toward an AI-native organization where learning from one part of the portfolio can improve execution across the entire portfolio.

Conclusion

Think9 Brain proposes an agentic AI workflow to improve decision velocity and institutional memory across a multi-brand organization.

The prototype architecture combines:

Semantic retrieval

Intent classification

Gemini-powered reasoning

Evidence grounding

Conflict detection

Action recommendations

Human-in-the-loop review

The current prototype uses synthetic Brand A data to demonstrate the proposed workflow.

The architecture provides a path toward a centralized intelligence layer capable of supporting Think9's 30+ brands.

The core principle is:

Scattered Knowledge
        |
        v
Centralized Intelligence
        |
        v
Evidence-backed Decisions
        |
        v
Faster Execution
        |
        v
Reusable Organizational Learning

Think9 AI & Intelligence Challenge

Project: Think9 Brain

Track: Decision Velocity & Institutional Memory

Type: Agentic AI / RAG / Institutional Intelligence Prototype

Prepared by: Honey Upadhyay
