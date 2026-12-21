import streamlit as st
import pdfplumber
from docx import Document
from docx.text.paragraph import Paragraph
from docx.table import Table
from io import BytesIO
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from resume_parser import process_resume, preprocess_text

st.set_page_config(
    page_title="Resume Screening AI",
    page_icon="📄",
    layout = "wide"
)

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    div.stButton > button {
        border-radius: 8px;
        height: 3rem;
        font-weight: 600;
    }

    div[data-testid="stFileUploader"] {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.title("📄 Resume Screening AI")

st.write(
    "Upload multiple resumes and compare them "
    "with a job description using NLP and Machine Learning."
)

st.divider()

# Job description input
col1, col2 = st.columns(2, gap="large")
with col1:
    st.markdown("### 📝 Job Description")

    job_description = st.text_area(
        "Enter Job Description",
        height=300,
        placeholder="Paste the complete job description here...",
        label_visibility="collapsed"
    )
with col2:
    st.markdown("### 📂 Upload Resumes")

    uploaded_files = st.file_uploader(
        "Upload PDF or DOCX files",
        type=["pdf", "docx"],
        accept_multiple_files=True,
        label_visibility="collapsed"
    )

    if uploaded_files:
        st.success(f"{len(uploaded_files)} resumes uploaded")

        #for file in uploaded_files:
         #   st.write(f"📄 {file.name}")


st.write("💡**Tip:** For best result, ensure your PDF is text-based (not scanned images) and the job description is complete.")

def extract_pdf_text(uploaded_file):

    resume_text = ""

    with pdfplumber.open(uploaded_file) as file:
        for page in file.pages:
            text = page.extract_text()

            if text:
                resume_text += text + "\n"

    return resume_text

def extract_docx_text(uploaded_file):

    resume_text = ""

    doc = Document(BytesIO(uploaded_file.getvalue()))

    for element in doc.element.body:

        if element.tag.endswith("}p"):
            paragraph = Paragraph(element, doc)

            if paragraph.text.strip():
                resume_text += paragraph.text + "\n"

        elif element.tag.endswith("}tbl"):
            table = Table(element, doc)

            for row in table.rows:
                row_data = []

                for cell in row.cells:
                    if cell.text.strip():
                        row_data.append(cell.text.strip())

                if row_data:
                    resume_text += " | ".join(row_data) + "\n"

    return resume_text

_, center_col, _ = st.columns([1, 2, 1])

with center_col:
    analyze_button = st.button(
        "🚀 Analyze Resumes",
        type="primary",
        use_container_width=True
    )

# Analyze Button
if analyze_button:
    if not job_description.strip():
        st.warning("Please enter a job description.")
    elif not uploaded_files:
        st.warning("Please upload at least one resume.")
    else:
        all_resumes = []

        for file in uploaded_files:

            if file.name.lower().endswith(".pdf"):
                resume_text = extract_pdf_text(
                    BytesIO(file.getvalue())
                )

            elif file.name.lower().endswith(".docx"):
                resume_text = extract_docx_text(file)

            details = process_resume(resume_text)

            details["file_name"] = file.name

            all_resumes.append(details)

        st.success("Resume processing completed!")

        st.subheader("Extracted Candidate Information")

        for resume in all_resumes:

            candidate = resume["candidate_info"]

            with st.expander(candidate["candidate_name"] or resume["file_name"]):

                st.write("**Candidate Name:**", candidate["candidate_name"])
                st.write("**Skills:**", ", ".join(candidate["skills"]))
                st.write("**Education:**", candidate["education"])
                st.write("**Experience:**", candidate["experience"])
                st.write("**Projects:**", candidate["projects"])

        processed_jd = preprocess_text(job_description)
        documents = []
        for resume in all_resumes:
            documents.append(resume["processed_text"])
        documents.append(processed_jd)

        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(documents)
        similarity_scores = cosine_similarity(tfidf_matrix[:-1], tfidf_matrix[-1])

        ranked_candidates = []

        for i, resume in enumerate(all_resumes):

            score = similarity_scores[i][0] * 100

            ranked_candidates.append({
                "Candidate Name": resume["candidate_info"]["candidate_name"],
                "Extracted Skills": resume["candidate_info"]["skills"],
                "Match Score": round(score, 2)
            })

        ranked_candidates = sorted(
            ranked_candidates,
            key=lambda x: x["Match Score"],
            reverse=True
        )

        report_df = pd.DataFrame(ranked_candidates)
        report_df.insert(0, "Rank", range(1, len(report_df) + 1))
        
        st.subheader("🏆 Candidate Ranking Report")

        st.dataframe(
            report_df[["Rank", "Candidate Name", "Extracted Skills", "Match Score"]],
            use_container_width=True,
            hide_index=True)
        
        csv_data = report_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Ranking Report",
            data=csv_data,
            file_name="candidate_ranking_report.csv",
            mime="text/csv")