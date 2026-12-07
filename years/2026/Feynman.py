# Βαλεντίνος Θεοφίλου

import streamlit as st
import re
from llm import DEFAULT_MODEL_NAME as MODEL_NAME, query_llm

TITLE = "Feynman"

def format_latex_for_streamlit(text: str) -> str:
    # Convert \[ ... \] to display math $$ ... $$ on its own lines
    text = re.sub(
        r"\\\[(.*?)\\\]",
        lambda m: f"\n$$\n{m.group(1).strip()}\n$$\n",
        text,
        flags=re.DOTALL,
    )
    # Convert \( ... \) to inline math $...$ (stripping inner spaces)
    text = re.sub(
        r"\\\((.*?)\\\)",
        lambda m: f"${m.group(1).strip()}$",
        text,
        flags=re.DOTALL,
    )
    return text

def run(api_key: str, api_endpoint: str):
    """Example module."""
    st.header("Feynman (Physics Explainer and solver)")
    st.caption("Enter a physics problem to solve, a physics concept to explain or get a physics problem to solve for practice")
    st.write("Enter a topic, choose language, select an academic level and choose the function.")

    topic_input = st.text_area("Topic", height=100)

    complexity_level = st.selectbox(
        "Academic level",
        ["Primary School", "Middle School", "High School", "University"],
    )

    output_language = st.radio(
        "Output Language",
        ["English", "Greek"],
        horizontal=True,
    )

    _function = st.selectbox(
        "Function",
        ["Solve a problem", "Explain a concept", "Give a practice problem"]
    )

    units = st.selectbox(
        "Units",
        ["S.I. units", "Natural units", "Imperial units", "CGS units"]
    )

    if st.button("Ask Feynman"):
        if not topic_input:
            st.warning("Please enter a topic first.")
            return
        if not _function:
            st.warning("Please choose a function")
            return

        if _function == "Solve a problem":
            final_prompt = (
                        f"Solve the following problem: '{topic_input}' "
                        f"specifically at a {complexity_level} level. "
                        f"For the solution use {units}. "
                        f"Provide the explanation in {output_language}."
                    )
        elif _function == "Explain a concept":
            final_prompt = (
                                f"Explain the following concept: '{topic_input}' "
                                f"specifically at a {complexity_level} level. "
                                f"For the explanation use {units}. "
                                f"Provide the explanation in {output_language}."
                            )

        elif _function == "Give a practice problem":
            final_prompt = (
                    f"Give a physics problem for the following topic: '{topic_input}' "
                    f"specifically at a {complexity_level} level. "
                    f"For the problem use {units}. "
                    f"Provide the problem in {output_language}."
                    )

        with st.spinner(f"Consulting {MODEL_NAME}..."):
            result = query_llm(final_prompt, api_key, api_endpoint)

        st.subheader("Result")
        st.markdown(format_latex_for_streamlit(result))
