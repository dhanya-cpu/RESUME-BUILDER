import streamlit as st
import pdfplumber
import re
import os

# =================== STREAMLIT CONFIG =====================
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.caption("Analyze resumes using AI (Stable Version – No DB)")

# =================== FILE UPLOAD ==========================
uploaded_file = st.file_uploader(
    "Upload your Resume (PDF only)",
    type=["pdf"]
)

# =================== TEXT EXTRACT =========================
def extract_text_from_pdf(pdf_file):
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

# =================== INFO EXTRACTION ======================
def extract_basic_info(text):
    email = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    phone = re.findall(r"\b\d{10}\b", text)

    skills_list = [
        "python", "java", "c++", "machine learning", "deep learning",
        "html", "css", "javascript", "sql", "data science", "ai"
    ]

    skills_found = [s for s in skills_list if s in text.lower()]

    return {
        "email": email[0] if email else "Not found",
        "phone": phone[0] if phone else "Not found",
        "skills": skills_found
    }

# =================== MAIN LOGIC ===========================
if uploaded_file is not None:
    with open(uploaded_file.name, "wb") as f:
        f.write(uploaded_file.getbuffer())

    try:
        text = extract_text_from_pdf(uploaded_file.name)
        data = extract_basic_info(text)
    except Exception as e:
        st.error("Unable to read PDF file.")
        st.stop()

    st.success("Resume processed successfully ✅")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📧 Contact Info")
        st.write("**Email:**", data["email"])
        st.write("**Phone:**", data["phone"])

    with col2:
        st.subheader("🛠 Skills Found")
        if data["skills"]:
            st.write(", ".join(data["skills"]))
        else:
            st.write("No skills detected")

    # =================== SCORE =============================
    score = min(len(data["skills"]) * 10, 100)
    st.subheader("📊 Resume Score")
    st.progress(score / 100)
    st.success(f"Score: {score}/100")

    # =================== SUGGESTION ========================
    st.subheader("🚀 Career Suggestion")
    if "python" in data["skills"] and "machine learning" in data["skills"]:
        st.info("Recommended Role: AI / ML Engineer")
    elif "java" in data["skills"]:
        st.info("Recommended Role: Java Developer")
    else:
        st.info("Recommended Role: Software Engineer")

    os.remove(uploaded_file.name)

st.markdown("---")
st.caption("© 2026 AI Resume Analyzer")
