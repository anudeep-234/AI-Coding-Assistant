import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from tools import optimize_code

st.title("⚡ Optimize Code")

code = st.text_area("Paste your code")

if st.button("Optimize"):
    if code.strip():
        with st.spinner("Optimizing..."):
            result = optimize_code(code)
        st.write(result)
    else:
        st.warning("Please enter some code.")