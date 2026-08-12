import os
import numpy as np
import streamlit as st

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from google import genai


# ==================================================
# ENVIRONMENT
# ==================================================

load_dotenv()


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Think9 Brain",
    page_icon=None,
    layout="wide"
)


# ==================================================
# GEMINI API
# Supports:
# 1. Streamlit Cloud Secrets
# 2. Local .env
# ==================================================

api_key = None

try:
    api_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    api_key = None

if not api_key:
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error(
        "GEMINI_API_KEY is not configured. "
        "Add it in Streamlit Cloud Secrets or your local .env file."
    )
    st.stop()


client = genai.Client(
    api_key=api_key
)

MODEL_NAME = "gemini-2.5-flash"


# ==================================================
# TITLE
# ==================================================

st.title("Think9 Brain")

st.subheader(
    "Agentic Institutional Intelligence Layer for 30+ Brands"
)

st.write(
    """
    Think9 Brain converts scattered organizational knowledge
    into evidence-backed intelligence for faster business
    decisions.
    """
)


# ==================================================
# EMBEDDING MODEL
# ==================================================

@st.cache_resource
def load_model():

    return SentenceTransformer(
        "all-MiniLM-L6-v2"
    )


model = load_model()


# ==================================================
# LOAD KNOWLEDGE DOCUMENTS
# ==================================================

DATA_FOLDER = "data"


def load_documents():

    documents = []

    if not os.path.exists(DATA_FOLDER):
        return documents

    for filename in os.listdir(DATA_FOLDER):

        filepath = os.path.join(
            DATA_FOLDER,
            filename
        )

        if filename.endswith(".txt"):

            with open(
                filepath,
                "r",
                encoding="utf-8"
            ) as file:

                text = file.read()

                documents.append(
                    {
                        "name": filename,
                        "text": text
                    }
                )

    return documents


documents = load_documents()


if not documents:

    st.error(
        "No knowledge documents found in the data folder."
    )

    st.stop()


# ==================================================
# CREATE DOCUMENT EMBEDDINGS
# ==================================================

@st.cache_data
def create_embeddings(texts):

    return model.encode(texts)


texts = [
    document["text"]
    for document in documents
]


embeddings = create_embeddings(
    texts
)


# ==================================================
# AGENT 1: INTENT AGENT
# ==================================================

def classify_intent(question):

    question_lower = question.lower()


    if any(
        word in question_lower
        for word in [
            "why",
            "problem",
            "issue",
            "reason",
            "failure",
            "underperform"
        ]
    ):

        return "Root Cause Analysis"


    if any(
        word in question_lower
        for word in [
            "recommend",
            "should",
            "action",
            "improve",
            "next"
        ]
    ):

        return "Action Recommendation"


    if any(
        word in question_lower
        for word in [
            "customer",
            "feedback",
            "complaint",
            "review"
        ]
    ):

        return "Customer Intelligence"


    if any(
        word in question_lower
        for word in [
            "marketing",
            "campaign",
            "conversion",
            "ctr"
        ]
    ):

        return "Marketing Intelligence"


    return "General Knowledge"


# ==================================================
# AGENT 2: RESEARCH / RETRIEVAL AGENT
# ==================================================

def retrieve_documents(
    question,
    top_k=3
):

    question_embedding = model.encode(
        [question]
    )


    scores = cosine_similarity(
        question_embedding,
        embeddings
    )[0]


    ranked_indices = np.argsort(
        scores
    )[::-1]


    results = []


    for index in ranked_indices[:top_k]:

        results.append(
            {
                "name": documents[index]["name"],
                "text": documents[index]["text"],
                "score": float(
                    scores[index]
                )
            }
        )


    return results


# ==================================================
# AGENT 3: DECISION / INSIGHT AGENT
# ==================================================

def generate_llm_analysis(
    question,
    intent,
    results
):

    context_parts = []


    for result in results:

        context_parts.append(
            f"""
SOURCE: {result['name']}

CONTENT:
{result['text']}
"""
        )


    context = "\n\n".join(
        context_parts
    )


    prompt = f"""
You are the Decision Intelligence Agent for Think9.

Think9 operates a portfolio of consumer brands.

Your job is to analyze retrieved organizational
knowledge and provide evidence-backed business
intelligence.

USER QUESTION:
{question}

DETECTED INTENT:
{intent}

RETRIEVED ORGANIZATIONAL KNOWLEDGE:

{context}

IMPORTANT RULES:

1. Use only the retrieved evidence.
2. Do not invent facts, numbers, events or sources.
3. Identify the most important business findings.
4. Explain likely root causes only when supported by evidence.
5. Provide practical recommended actions.
6. Mention the source supporting important claims.
7. If evidence is insufficient, clearly say so.
8. Identify contradictions if they exist.
9. Keep the response concise and useful for a business decision.

Return the answer using exactly these sections:

## Executive Summary

Give a concise summary of the situation.

## Key Findings

List the most important findings.

## Evidence

Explain which retrieved sources support the findings.

## Recommended Actions

Give practical next steps for the relevant team.

## Risks or Conflicts

Mention uncertainty, conflicting information,
or missing evidence.

## Human Decision Required

Explain what should be reviewed or approved
by a human decision-maker.
"""


    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text


    except Exception as error:

        return (
            "LLM generation failed.\n\n"
            f"Error: {error}"
        )


# ==================================================
# AGENT 4: CONFLICT DETECTION AGENT
# ==================================================

def detect_conflicts(results):

    if len(results) < 2:

        return (
            "Insufficient sources for "
            "cross-document conflict analysis."
        )


    comparison_text = "\n\n".join(
        [
            f"""
SOURCE: {result['name']}

{result['text']}
"""
            for result in results
        ]
    )


    prompt = f"""
You are the Conflict Detection Agent for Think9.

Compare the following organizational documents:

{comparison_text}

Look specifically for:

1. Contradictory numbers
2. Contradictory claims
3. Different dates
4. Different explanations for the same event
5. No meaningful contradiction

Do not invent contradictions.

Return:

STATUS: CLEAR

or

STATUS: CONFLICT DETECTED

Then provide a short explanation.
"""


    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text


    except Exception as error:

        return (
            "Conflict detection failed.\n\n"
            f"Error: {error}"
        )


# ==================================================
# USER INTERFACE
# ==================================================

st.divider()


col1, col2 = st.columns(
    [1, 3]
)


# ==================================================
# LEFT PANEL
# ==================================================

with col1:

    st.markdown("### Brand")


    brand = st.selectbox(
        "Select brand",
        ["Brand A"]
    )


    st.markdown(
        "### Intelligence Agents"
    )


    st.write("Research Agent")
    st.write("Decision Agent")
    st.write("Conflict Agent")
    st.write("Insight Agent")
    st.write("Action Agent")


# ==================================================
# RIGHT PANEL
# ==================================================

with col2:

    st.markdown(
        "### Ask Think9 Brain"
    )


    question = st.text_input(
        "Ask a business question",
        placeholder=(
            "Why did Brand A's product "
            "launch underperform?"
        )
    )


    ask_button = st.button(
        "Ask Think9 Brain",
        use_container_width=True
    )


# ==================================================
# EXECUTION
# ==================================================

if ask_button and question:

    with st.spinner(
        "Research, decision and conflict agents are working..."
    ):

        # ------------------------------------------
        # Intent Agent
        # ------------------------------------------

        intent = classify_intent(
            question
        )


        # ------------------------------------------
        # Research Agent
        # ------------------------------------------

        results = retrieve_documents(
            question
        )


        # ------------------------------------------
        # Decision / Insight Agent
        # ------------------------------------------

        analysis = generate_llm_analysis(
            question,
            intent,
            results
        )


        # ------------------------------------------
        # Conflict Agent
        # ------------------------------------------

        conflict = detect_conflicts(
            results
        )


    st.success(
        "Analysis completed using Think9 Brain agents."
    )


    # ==================================================
    # INTENT
    # ==================================================

    st.markdown(
        "### Detected Intent"
    )

    st.info(
        intent
    )


    # ==================================================
    # AI ANALYSIS
    # ==================================================

    st.markdown(
        "### AI Decision Intelligence"
    )

    st.markdown(
        analysis
    )


    # ==================================================
    # EVIDENCE
    # ==================================================

    st.markdown(
        "### Retrieved Evidence"
    )


    for result in results:

        with st.expander(
            f"{result['name']} - relevance "
            f"{result['score']:.2f}"
        ):

            st.write(
                result["text"]
            )


    # ==================================================
    # CONFLICT
    # ==================================================

    st.markdown(
        "### Conflict Detection"
    )

    st.write(
        conflict
    )


    # ==================================================
    # HUMAN-IN-THE-LOOP
    # ==================================================

    st.markdown(
        "### Human-in-the-Loop"
    )

    st.warning(
        """
        AI-generated recommendations should be reviewed
        by the relevant brand or team owner before
        high-impact business decisions are executed.
        """
    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "Think9 Brain - Agentic AI Prototype"
)