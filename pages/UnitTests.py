import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from tools import generate_tests

st.title("✅ Generate Unit Tests")

code = st.text_area("Paste your code")

if st.button("Generate"):
    if code.strip():
        with st.spinner("Generating Tests..."):
            result = generate_tests(code)
        st.code(result)
    else:
        st.warning("Please enter some code.")