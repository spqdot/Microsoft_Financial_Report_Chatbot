import streamlit as st
from rag import ask_question

st.set_page_config(page_title="Microsoft Financial Report AI", layout="wide")

st.title("📊 Microsoft Financial Report AI Assistant")

st.write("Ask questions about the annual report (revenue, KPIs, risks, etc.)")

query = st.text_input("Enter your question:")

if query:
    with st.spinner("Analyzing report..."):
        answer, sources = ask_question(query)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Sources")
    for doc in sources:
        st.write(doc.page_content[:500])
        st.write("---")