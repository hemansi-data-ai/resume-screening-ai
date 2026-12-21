# Resume Screening AI

An NLP-based resume screening application built using Python and Streamlit. It extracts candidate information from PDF and DOCX resumes and compares resumes with a given job description using TF-IDF vectorization and cosine similarity.

## Features

- Upload multiple PDF and DOCX resumes.
- Extract text from PDF and DOCX files.
- Extract candidate names using spaCy Named Entity Recognition.
- Identify technical skills using spaCy EntityRuler.
- Extract resume sections such as summary, education, experience, and projects.
- Compare resumes with a job description.
- Calculate textual similarity scores.
- Rank candidates based on their match scores.
- Display extracted candidate information.
- Download candidate ranking reports in CSV format.

## Technologies Used

- Python
- Streamlit
- spaCy
- PDFPlumber
- Python-docx
- Pandas
- Scikit-learn
- TF-IDF
- Cosine Similarity

## Project Structure

```text
Resume Screening AI/
├── resume_screening_sample_pdfs/
├── screenshot/
├── .gitignore
├── app.py
├── candidate_ranking_report.csv
├── job_description.txt
├── requirements.txt
├── resume_parser.py
├── vars.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/hemansi-data-ai/resume-screening-ai
cd resume-screening-ai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Download the spaCy English language model

```bash
python -m spacy download en_core_web_sm
```

### 6. Run the application

```bash
streamlit run app.py
```

## How It Works

1. The user enters a job description.
2. The user uploads one or more PDF or DOCX resumes.
3. PDFPlumber and Python-docx extract resume text.
4. spaCy identifies candidate names and technical skills.
5. Resume sections are extracted using predefined section headings.
6. Text preprocessing removes stopwords and punctuation and applies lemmatization.
7. TF-IDF converts resume and job description text into numerical vectors.
8. Cosine similarity calculates textual similarity between each resume and the job description.
9. Candidates are ranked by their similarity scores.
10. The ranking report can be downloaded as a CSV file.

## Matching Algorithm

**TF-IDF (Term Frequency–Inverse Document Frequency):** Converts text documents into numerical representations based on the importance of words.

**Cosine Similarity:** Measures similarity between the resume vectors and job description vector.

The resulting match score is a textual similarity score, not a probability or a definitive measure of candidate suitability.

## Output

The application displays:

- Candidate name
- Extracted technical skills
- Match score
- Candidate ranking

Users can download the ranking report in CSV format.

## Author

**Hemansi**  
Data Analytics & AI/ML Learner  
GitHub: https://github.com/hemansi-data-ai  
