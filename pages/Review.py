import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from tools import review_code

st.title("📝 Code Review")

code = st.text_area("Paste your code")

if st.button("Review"):
    if code.strip():
        with st.spinner("Reviewing..."):
            result = review_code(code)
        st.write(result)
    else:
        st.warning("Please enter some code.")