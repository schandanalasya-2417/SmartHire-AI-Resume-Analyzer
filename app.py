import streamlit as st
import re

st.set_page_config(page_title="SmartHire | Resume Analyzer", page_icon="📄", layout="centered")
st.title("📄 SmartHire – AI-Based Resume Analyzer")
st.caption("A simple skill-matching prototype that compares resume text with a job description.")

def extract_keywords(text):
    words = re.findall(r"[a-zA-Z][a-zA-Z+#.]{1,}", text.lower())
    stop = {"and","the","for","with","from","this","that","you","your","are","was","have","has","will","into","our","job","role","candidate","work","working"}
    return set(w for w in words if w not in stop)

resume = st.text_area("Paste your resume text", height=220, placeholder="Paste resume content here...")
job = st.text_area("Paste the job description", height=220, placeholder="Paste job description here...")

if st.button("Analyze Resume", type="primary"):
    if not resume.strip() or not job.strip():
        st.warning("Please enter both resume text and a job description.")
    else:
        resume_words = extract_keywords(resume)
        job_words = extract_keywords(job)
        matched = sorted(resume_words & job_words)
        missing = sorted(job_words - resume_words)
        score = round((len(matched) / len(job_words) * 100), 1) if job_words else 0

        st.subheader("Analysis Results")
        st.metric("Keyword match (rough estimate)", f"{score}%")
        st.caption("This is a simple keyword overlap estimate, not an ATS score or hiring prediction.")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Matched keywords**")
            if matched:
                st.write(", ".join(matched))
            else:
                st.write("No matching keywords found.")
        with col2:
            st.markdown("**Keywords to consider adding (if accurate)**")
            if missing:
                st.write(", ".join(missing))
            else:
                st.write("No unmatched keywords found.")

        st.markdown("**Suggestion:** Tailor your resume to the job description, but only include skills and experience you genuinely have.")
