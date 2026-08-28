import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from tools import analyze_complexity

st.title("📊 Complexity Analyzer")

code = st.text_area("Paste your code")

if st.button("Analyze"):
    if code.strip():
        with st.spinner("Analyzing..."):
            result = analyze_complexity(code)
        st.write(result)
    else:
        st.warning("Please enter some code.")