import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from tools import debug_code

st.title("🐞 Debug Code")

code = st.text_area("Paste your code")

if st.button("Debug"):
    if code.strip():
        with st.spinner("Finding bugs..."):
            result = debug_code(code)
        st.write(result)
    else:
        st.warning("Please enter some code.")