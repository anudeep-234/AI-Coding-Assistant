import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from tools import convert_code

st.title("🔄 Convert Code")

language = st.selectbox(
    "Convert To",
    [
        "Python",
        "Java",
        "C++",
        "JavaScript"
    ]
)

code = st.text_area("Paste your code")

if st.button("Convert"):
    if code.strip():
        with st.spinner("Converting..."):
            result = convert_code(code, language)
        st.code(result)
    else:
        st.warning("Please enter some code.")