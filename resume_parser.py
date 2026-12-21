import pdfplumber
from docx import Document
from docx.text.paragraph import Paragraph
from docx.table import Table
from pathlib import Path
import spacy 
import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from vars import all_resumes, resume_files, patterns, documents, ranked_candidates, section_mapping, education_patterns, expe_patterns

vectorizer = TfidfVectorizer()

nlp = spacy.load("en_core_web_sm")
ruler = nlp.add_pipe("entity_ruler", before = "ner")
ruler.add_patterns(patterns)

def extract_pdf_text(file_path):

    resume_text = ""

    with pdfplumber.open(file_path) as file:
        for page in file.pages:
            text = page.extract_text()
            if text:
                resume_text += text +"\n"

    return resume_text

def extract_docx_text(file_path):
    resume_text = ""

    doc = Document(file_path)

    for element in doc.element.body:

        # Extract paragraphs
        if element.tag.endswith("}p"):
            paragraph = Paragraph(element, doc)

            if paragraph.text.strip():
                resume_text += paragraph.text + "\n"

        # Extract tables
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

def extract_candidate_info(resume_text):

    candidate_info = {
        "candidate_name": "",
        "summary": "",
        "skills": [],
        "education": "",
        "experience": "",
        "projects": ""
    }

    # Candidate name
    possible_names = extract_person_candidates(resume_text)

    if possible_names:
        candidate_info["candidate_name"] = possible_names[0].split("\n")[0].strip()

    # Skills using EntityRuler
    doc = nlp(resume_text)

    for entity in doc.ents:
        if entity.label_ == "SKILL":
            candidate_info["skills"].append(entity.text)

    candidate_info["skills"] = list(
        dict.fromkeys(candidate_info["skills"])
    )

    # Extract sections using mapping
    for section_name in ["summary", "education", "experience", "projects"]:

        candidate_info[section_name] = extract_section(
            resume_text,
            section_name,
            section_mapping
        )

    return candidate_info

def preprocess_text(text):

    doc = nlp(text)
    processed_tokens = []

    for token in doc:
        if not token.is_stop and not token.is_punct:
            processed_tokens.append(token.lemma_.lower())

    return " ".join(processed_tokens)

def extract_experience(text):   

    experience = []
    for pattern in expe_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        experience.extend(matches)

    return list(dict.fromkeys(experience))

def extract_education(text):

    education = []

    for pattern in education_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        education.extend(matches)

    return list(dict.fromkeys(education))


def extract_section(text, section_name, section_mapping):

    lines = text.split("\n")

    # Get all alternative headings for this section
    target_headings = section_mapping[section_name]

    # Collect all possible section headings
    all_headings = [
        heading
        for headings in section_mapping.values()
        for heading in headings
    ]

    section_content = []
    is_target_section = False

    for line in lines:

        clean_line = line.strip().upper()

        # Check whether current line is the target heading
        if clean_line in target_headings:
            is_target_section = True
            continue

        # Stop when another section heading appears
        if clean_line in all_headings:
            if is_target_section:
                break

        if is_target_section:
            section_content.append(line.strip())

    return "\n".join(section_content).strip()

def extract_person_candidates(text):

    doc = nlp(text)

    candidates = []

    for entity in doc.ents:
        if entity.label_ == "PERSON":
            candidates.append(entity.text)

    return list(dict.fromkeys(candidates))


def parse_resume(file_path):

    # Extract PDF text
    file_extension = file_path.suffix.lower()
    if file_extension == ".pdf":
        resume_text = extract_pdf_text(file_path)
    elif file_extension == ".docx":
        resume_text = extract_docx_text(file_path)
    else:
        raise ValueError("Unsupported file format. Please upload PDF or DOCX.")

    # Extract candidate information
    candidate_info = extract_candidate_info(resume_text)

    # Preprocess resume text
    processed_text = preprocess_text(resume_text)

    return {
        "file_name": file_path.name,
        "original_text": resume_text,
        "processed_text": processed_text,
        "candidate_info": candidate_info
    }

def process_resume(resume_text):

    candidate_info = extract_candidate_info(resume_text)

    processed_text = preprocess_text(resume_text)

    return {
        "original_text": resume_text,
        "processed_text": processed_text,
        "candidate_info": candidate_info
    }

def read_job_description(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        job_description = file.read()

    return job_description

if __name__ == "__main__":
    jd_path = Path("job_description.txt")

    job_description = read_job_description(jd_path)
    processed_jd = preprocess_text(job_description)

    for file in resume_files:
        details = parse_resume(file)
        all_resumes.append(details)

    for resume in all_resumes:
        documents.append(resume["processed_text"])

    documents.append(processed_jd)

    tfidf_metrix = vectorizer.fit_transform(documents)
    
    similarity_scores = cosine_similarity(tfidf_metrix[:-1], tfidf_metrix[-1])

    for i, resume in enumerate(all_resumes):

        score = similarity_scores[i][0] * 100

        ranked_candidates.append({
            "candidate_name": resume["candidate_info"]["candidate_name"],
            "extracted_skills": resume["candidate_info"]["skills"],
            "match_score": round(score, 2)
        })

    ranked_candidates = sorted(
        ranked_candidates,
        key=lambda x: x["match_score"],
        reverse=True)

    print("\n========== CANDIDATE RANKING REPORT ==========\n")

    for rank, candidate in enumerate(ranked_candidates, start=1):
        print(f"Rank: {rank}")
        print(f"Candidate: {candidate['candidate_name']}")
        print(f"Top Skills: {', '.join(candidate['extracted_skills'])}")
        print(f"Match Score: {candidate['match_score']}%")
        print("---------------------------------------------")

    report_df = pd.DataFrame(ranked_candidates)
    report_df.to_csv("candidate_ranking_report.csv", index = False)
    print(report_df)