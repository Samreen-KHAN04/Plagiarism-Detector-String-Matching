import streamlit as st

from src.preprocess import clean_text
from src.similarity import similarity_percentage
from src.kmp import kmp_search
from src.rabin_karp import rabin_karp
from src.match_extractor import get_matching_sentences
from src.report_generator import generate_report


def plagiarism_status(score):

    if score < 30:
        return "Low Plagiarism"

    elif score < 70:
        return "Moderate Plagiarism"

    return "High Plagiarism"


st.set_page_config(
    page_title="Plagiarism Detector",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Plagiarism Detector")

with st.sidebar:

    st.header("Algorithms Used")

    st.write("✓ Naive Matching")
    st.write("✓ KMP Algorithm")
    st.write("✓ Rabin-Karp Algorithm")
    st.write("✓ Similarity Analysis")
    st.write("✓ Report Generation")

original = st.text_area(
    "Original Document",
    height=200
)

submitted = st.text_area(
    "Submitted Document",
    height=200
)

if st.button("Check Plagiarism"):

    original_clean = clean_text(original)
    submitted_clean = clean_text(submitted)

    score = similarity_percentage(
        original_clean,
        submitted_clean
    )

    status = plagiarism_status(score)

    matches = get_matching_sentences(
        original,
        submitted
    )

    pattern = "rabin karp"

    kmp_result = kmp_search(
        submitted_clean,
        pattern
    )

    rk_result = rabin_karp(
        submitted_clean,
        pattern
    )

    report = generate_report(
        score,
        status,
        matches,
        kmp_result,
        rk_result
    )

    st.success(
        f"Plagiarism Percentage: {score}%"
    )

    if score < 30:
        st.info(f"Status: {status}")

    elif score < 70:
        st.warning(f"Status: {status}")

    else:
        st.error(f"Status: {status}")

    st.subheader("Matched Sentences")

    if matches:

        for sentence in matches:
            st.write("✓", sentence)

    else:
        st.write("No matches found.")

    st.subheader("Algorithm Results")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "KMP Matches",
            len(kmp_result)
        )

        st.write(
            "Positions:",
            kmp_result
        )

    with col2:

        st.metric(
            "Rabin-Karp Matches",
            len(rk_result)
        )

        st.write(
            "Positions:",
            rk_result
        )

    st.subheader("Generated Report")

    st.text_area(
        "Report",
        report,
        height=300
    )

    st.download_button(
        label="Download Report",
        data=report,
        file_name="plagiarism_report.txt",
        mime="text/plain"
    )