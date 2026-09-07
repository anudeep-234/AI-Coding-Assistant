import streamlit as st
from tools import run_agent

st.set_page_config(page_title="AI Agent")

st.title("🧠 AI Agent")
st.caption("Describe what you want done — the agent picks the right tool for you.")

code = st.text_area("Paste your code here", height=250)
user_request = st.text_input(
    "What do you want done? (e.g. 'explain this', 'find bugs', 'convert to JavaScript')"
)

if st.button("Run Agent"):

    if code.strip() == "":
        st.warning("Please paste some code.")
    elif user_request.strip() == "":
        st.warning("Please describe what you want done.")
    else:
        with st.spinner("Agent is deciding what to do..."):
            action, result = run_agent(code, user_request)

        st.info(f"Agent chose: **{action}**")
        st.subheader("Result")
        st.write(result)