import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from tools import explain_code

st.set_page_config(page_title="AI Coding Assistant")

st.title("🤖 AI Coding Assistant")

code = st.text_area("Paste your code here")

if st.button("Explain Code"):

    if code.strip() == "":
        st.warning("Please paste some code.")
    else:

        with st.spinner("Thinking..."):

            result = explain_code(code)

        st.subheader("Explanation")

        st.write(result)