# HDFC Mutual Fund FAQ Assistant (Facts-Only)

## Overview
This project is a facts-only FAQ assistant for mutual fund schemes under HDFC Mutual Fund. It answers factual queries such as expense ratio, exit load, minimum SIP, lock-in (ELSS), riskometer, benchmark, and regulatory concepts using only official sources.

⚠️ The assistant does NOT provide investment advice.

---

## Scope
- **Product Context:** Groww
- **AMC:** HDFC Mutual Fund
- **Schemes Covered:**
  - HDFC Flexi Cap Fund
  - HDFC Mid Cap Fund
  - HDFC Small Cap Fund
  - HDFC Balanced Advantage Fund
  - HDFC Tax Saver Fund (ELSS)

---

## Features
- Facts-only Q&A (≤3 sentences per response)
- Source citation included in every answer
- Refusal of opinion/advice-based queries
- Lightweight RAG (retrieval from curated dataset)
- Fallback mechanism if LLM fails

---

## Example Queries
- Minimum SIP for HDFC Mid Cap Fund
- Lock-in period for ELSS
- What is riskometer?
- SEBI guidelines for mutual funds

---

## Tech Stack
- Python
- Streamlit (UI)
- Groq API (LLaMA3 model)
- Rule-based retrieval (RAG)

---

## Setup Instructions

### 1. Install dependencies
```bash
pip install streamlit groq