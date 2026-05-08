import streamlit as st
from parser import extract_text
from llm import edit_resume

st.set_page_config(page_title="ATS Resume Optimizer", page_icon="📄", layout="wide")

# --- Load API key from secrets ---
try:
    api_key = st.secrets["GROQ_API_KEY"]
except KeyError:
    st.error("GROQ_API_KEY not set. Add it to Streamlit secrets.")
    st.stop()

# --- Sidebar ---
with st.sidebar:
    st.title("⚙️ How it works")
    st.markdown(
        "1. Upload your resume\n"
        "2. Paste the job description\n"
        "3. Click Optimize\n"
        "4. Download the tailored resume"
    )
    st.markdown("---")
    st.caption("Model: llama-3.3-70b via Groq")

# --- Main ---
st.title("📄 ATS Resume Optimizer")
st.caption("Tailors your resume to a job description to maximize ATS match score.")

col1, col2 = st.columns(2, gap="large")

with col1:
    st.subheader("Resume")
    resume_file = st.file_uploader(
        "Upload resume", type=["pdf", "docx", "txt"], label_visibility="collapsed"
    )
    if resume_file:
        st.success(f"Loaded: {resume_file.name}")

with col2:
    st.subheader("Job Description")
    job_description = st.text_area(
        "Paste job description",
        height=300,
        placeholder="Paste the full job description here...",
        label_visibility="collapsed",
    )

st.markdown("---")

if st.button("⚡ Optimize Resume", type="primary", use_container_width=True):
    errors = []
    if not resume_file:
        errors.append("Upload a resume file.")
    if not job_description.strip():
        errors.append("Paste a job description.")

    if errors:
        for e in errors:
            st.error(e)
    else:
        with st.spinner("Parsing resume and optimizing..."):
            try:
                resume_text = extract_text(resume_file)
                edited = edit_resume(resume_text, job_description, api_key)

                st.success("✅ Optimization complete!")
                st.subheader("Optimized Resume")
                st.text_area(
                    "Result", value=edited, height=500, label_visibility="collapsed"
                )
                st.download_button(
                    label="⬇️ Download as .txt",
                    data=edited,
                    file_name="optimized_resume.txt",
                    mime="text/plain",
                    use_container_width=True,
                )
            except ValueError as e:
                st.error(str(e))
            except Exception as e:
                st.error(f"Unexpected error: {str(e)}")
