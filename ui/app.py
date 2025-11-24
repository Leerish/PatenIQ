import streamlit as st
import requests
import re

API_URL = "http://127.0.0.1:8000/search"

st.set_page_config(page_title="Patent Search Engine", layout="wide")
st.title("🔍 Patent Search Engine")
st.write("Search through 7,500 processed patents instantly using Elasticsearch!")

query = st.text_input("Enter your search query")

if st.button("Search"):
    with st.spinner("Searching..."):
        response = requests.get(API_URL, params={"q": query})
        results = response.json()

    st.write(f"### Found {len(results)} results")

    for r in results:
        source = r["_source"]

        with st.container():
            st.subheader(source["Title"])
            st.write(f"**Patent ID:** {source['Patent ID']}")
            st.write(f"**Assignee:** {source['Assignee']}")
            st.write(f"**Priority Date:** {source['Priority Date']}")
            st.write(f"**Publication Date:** {source['Publication Date']}")
            st.write("---")
            st.write("### Abstract")
            st.write(source["Abstract"])

            with st.expander("View Claims"):
                st.write(source["Claims"])

            with st.expander("View Description"):
                st.write(source["Description"])

            st.markdown("---")


