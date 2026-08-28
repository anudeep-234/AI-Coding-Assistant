import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from tools import explain_code

st.title("📖 Explain Code")

code = st.text_area("Paste your code here")

if st.button("Explain"):
    if code.strip():
        with st.spinner("Explaining..."):
            result = explain_code(code)
        st.write(result)
    else:
        st.warning("Please enter some code.")