from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

resume_folder = BASE_DIR / "resume_screening_sample_pdfs"

resume1 = resume_folder / "resume_01.pdf"
resume2 = resume_folder / "resume_02.docx"
resume3 = resume_folder / "resume_03.pdf"

all_resumes = []
documents = []
ranked_candidates = []

resume_files = [
    Path(resume1),
    Path(resume2),
    Path(resume3)
]

patterns = [
    # Programming languages
    {"label": "SKILL", "pattern": "Python"},
    {"label": "SKILL", "pattern": "Java"},
    {"label": "SKILL", "pattern": "SQL"},

    # Data science
    {"label": "SKILL", "pattern": "Pandas"},
    {"label": "SKILL", "pattern": "NumPy"},
    {"label": "SKILL", "pattern": "Matplotlib"},
    {"label": "SKILL", "pattern": "Seaborn"},
    {"label": "SKILL", "pattern": "Power BI"},

    # Machine learning and deep learning
    {"label": "SKILL", "pattern": "Machine Learning"},
    {"label": "SKILL", "pattern": "Deep Learning"},
    {"label": "SKILL", "pattern": "Scikit-learn"},
    {"label": "SKILL", "pattern": "TensorFlow"},
    {"label": "SKILL", "pattern": "PyTorch"},

    # Development tools
    {"label": "SKILL", "pattern": "OpenCV"},
    {"label": "SKILL", "pattern": "Flask"},
    {"label": "SKILL", "pattern": "Django"},
    {"label": "SKILL", "pattern": "REST API"}
]

section_mapping = {
        "summary": [
            "PROFESSIONAL SUMMARY",
            "PROFILE",
            "CAREER OBJECTIVE",
            "ABOUT ME"
        ],

        "skills": [
            "TECHNICAL SKILLS",
            "CORE COMPETENCIES",
            "TECHNICAL TOOLKIT",
            "SKILLS"
        ],

        "education": [
            "EDUCATION",
            "ACADEMIC BACKGROUND",
            "EDUCATION & TRAINING",
            "QUALIFICATION"
        ],

        "experience": [
            "EXPERIENCE",
            "WORK HISTORY",
            "PROFESSIONAL EXPERIENCE",
            "INTERNSHIP EXPERIENCE"
        ],

        "projects": [
            "PROJECTS",
            "SELECTED WORK",
            "PROJECT PORTFOLIO",
            "PROJECT EXPERIENCE"
        ]
    }

education_patterns = [
        r"\bB\.?Tech\b",
        r"\bB\.?E\.?\b",
        r"\bM\.?Tech\b",
        r"\bM\.?E\.?\b",
        r"\bB\.?Sc\b",
        r"\bM\.?Sc\b",
        r"\bBCA\b",
        r"\bMCA\b",
        r"\bMBA\b",
        r"\bDiploma\b",
        r"\bBachelor(?:'s)?\s+of\s+[\w\s]+",
        r"\bMaster(?:'s)?\s+of\s+[\w\s]+"
    ]

expe_patterns = [
        r"\d+\+?\s+years?\s+of\s+experience",
        r"\d+\+?\s+years?",
        r"\d+\+?\s+months?\s+of\s+experience"
    ]