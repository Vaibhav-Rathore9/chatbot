import streamlit as st
from groq import Groq

# -------------------------------
# UI
# -------------------------------
st.set_page_config(page_title="HDFC MF FAQ Assistant")

st.title("HDFC Mutual Fund FAQ Assistant")
st.write("Facts-only. No investment advice.")

st.write("### Example questions:")
st.write("- Minimum SIP for HDFC Mid Cap Fund")
st.write("- Lock-in period for ELSS")
st.write("- What is riskometer?")
st.write("- SEBI guidelines for mutual funds")

# -------------------------------
# API KEY
# -------------------------------
groq_api_key = st.text_input("Enter Groq API Key", type="password")

if not groq_api_key:
    st.info("Please add your Groq API key to continue.")
    st.stop()

client = Groq(api_key=groq_api_key)

# -------------------------------
# DATASET (ALL YOUR LINKS USED)
# -------------------------------
documents = [
    {
        "scheme": "flexi cap",
        "text": "HDFC Flexi Cap Fund minimum SIP is ₹100. Riskometer is Very High. Benchmark is NIFTY 500 TRI.",
        "source": "https://www.hdfcfund.com/explore/mutual-funds/hdfc-flexi-cap-fund/direct"
    },
    {
        "scheme": "mid cap",
        "text": "HDFC Mid Cap Fund minimum SIP is ₹100. Exit load is 1% if redeemed within 1 year. Risk level is Very High.",
        "source": "https://www.hdfcfund.com/explore/mutual-funds/hdfc-mid-cap-fund/regular"
    },
    {
        "scheme": "small cap",
        "text": "HDFC Small Cap Fund has exit load of 1% if redeemed within 1 year. Risk level is Very High.",
        "source": "https://www.hdfcfund.com/explore/mutual-funds/hdfc-small-cap-fund/regular"
    },
    {
        "scheme": "balanced advantage",
        "text": "HDFC Balanced Advantage Fund is a hybrid fund with dynamic allocation.",
        "source": "https://www.hdfcfund.com/explore/mutual-funds/hdfc-balanced-advantage-fund/regular"
    },
    {
        "scheme": "elss",
        "text": "HDFC Tax Saver Fund (ELSS) has a mandatory lock-in period of 3 years.",
        "source": "https://www.hdfcfund.com/explore/mutual-funds/hdfc-elss-tax-saver/regular"
    },
    {
        "scheme": "riskometer",
        "text": "Riskometer indicates the level of risk in a mutual fund scheme such as low, moderate, high, or very high.",
        "source": "https://investor.sebi.gov.in/riskometer.html"
    },
    {
        "scheme": "expense ratio",
        "text": "Expense ratio represents the annual cost of managing a mutual fund scheme and is expressed as a percentage of assets.",
        "source": "https://www.hdfcfund.com/statutory-disclosure/total-expense-ratio-of-mutual-fund-schemes/reports"
    },
    {
        "scheme": "glossary",
        "text": "NAV refers to Net Asset Value which represents the per-unit value of a mutual fund scheme.",
        "source": "https://www.hdfcfund.com/glossary"
    },
    {
        "scheme": "sebi",
        "text": "SEBI regulates mutual funds in India to ensure investor protection and transparency. Mutual funds must disclose risks, fees, and important information as per SEBI regulations.",
        "source": "https://www.sebi.gov.in/"
    },
    {
        "scheme": "grievance",
        "text": "Investors can raise complaints through AMC grievance redressal mechanisms for mutual fund related issues.",
        "source": "https://www.hdfcfund.com/information/grievances-redressal-mechanism"
    },
    {
        "scheme": "nav",
        "text": "NAV (Net Asset Value) is the per-unit price of a mutual fund calculated based on the value of its assets.",
        "source": "https://www.hdfcfund.com/nav-and-idcw"
    }
]

# -------------------------------
# REFUSAL LOGIC
# -------------------------------
def is_advice_question(query):
    keywords = [
        "should i", "best", "better", "recommend",
        "invest", "worth", "compare", "which fund"
    ]
    query = query.lower()
    return any(k in query for k in keywords)

# -------------------------------
# RETRIEVAL LOGIC (IMPROVED)
# -------------------------------
def retrieve_doc(query):
    query_lower = query.lower()

    # Step 1: scheme/entity match
    for doc in documents:
        if doc["scheme"] in query_lower:
            return doc

    # Step 2: special keywords
    if "sebi" in query_lower:
        return next(d for d in documents if d["scheme"] == "sebi")

    if "riskometer" in query_lower:
        return next(d for d in documents if d["scheme"] == "riskometer")

    # Step 3: fallback keyword scoring
    best_doc = None
    best_score = 0

    for doc in documents:
        score = sum(word in doc["text"].lower() for word in query_lower.split())
        if score > best_score:
            best_score = score
            best_doc = doc

    return best_doc

# -------------------------------
# GROQ LLM
# -------------------------------
def generate_answer(query, doc):
    try:
        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {
                    "role": "system",
                    "content": "You are a Mutual Fund FAQ assistant. Answer ONLY using provided context. No advice. Max 3 sentences. Always include the source link."
                },
                {
                    "role": "user",
                    "content": f"""
Context:
{doc['text']}

Source:
{doc['source']}

Question:
{query}
"""
                }
            ],
            temperature=0
        )

        return response.choices[0].message.content

    except Exception:
        return f"{doc['text']}\n\nSource: {doc['source']}"

# -------------------------------
# CHAT STATE
# -------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------------
# DISPLAY CHAT
# -------------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------------------
# USER INPUT
# -------------------------------
if query := st.chat_input("Ask a factual question..."):

    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    # refusal
    if is_advice_question(query):
        answer = "I can only provide factual information about mutual funds. For investment decisions or comparisons, please refer to official sources such as SEBI or the scheme factsheet."
    else:
        doc = retrieve_doc(query)

        if not doc:
            answer = "I could not find this information in the official sources provided."
        else:
            answer = generate_answer(query, doc)

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer}) 