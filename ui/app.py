import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="PostgreSQL docs assistant")
st.title("PostgreSQL docs assistant")
st.caption(
    "Answers come only from 99 sections of the PostgreSQL 19 documentation. "
    "Do not enter confidential information: your question is sent to an external AI service."
)

question = st.text_input("Ask a question", max_chars=500)

if st.button("Ask") and question.strip():
    with st.spinner("Searching the docs..."):
        try:
            response = requests.post(
                f"{API_URL}/ask", json={"question": question}, timeout=60
            )
            response.raise_for_status()
        except requests.RequestException as exc:
            st.error(f"Could not get an answer: {exc}")
            st.stop()

    data = response.json()
    st.markdown(data["answer"])

    if not data["answer"].strip().startswith("I don't know"):
        pages = {}
        for source in data["sources"]:
            pages.setdefault((source["title"], source["url"]), []).append(source["passage"])
        with st.expander("Sources"):
            for (title, url), numbers in pages.items():
                st.markdown(f"- [{title}]({url}) (passages {', '.join(map(str, numbers))})")
