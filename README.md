# AI Resume Analyzer & Job Recommendation System

Upload a PDF/DOCX resume -> get extracted skills, match scores for 7 job roles, top-3 recommendations,
missing skills and a learning roadmap. Built with Python, scikit-learn (TF-IDF + cosine similarity) and Streamlit.

## Workflow
Upload -> Extract text -> Clean -> Extract skills -> Load roles -> TF-IDF/cosine + skill coverage -> Score -> Recommend -> Gaps + Roadmap

## Setup
```bash
pip install -r requirements.txt
streamlit run app.py
```

## How the match score works
`score = 70% x skill coverage (required skills found / required skills) + 30% x TF-IDF cosine similarity`
(similarity is resume text vs. role skills + description).

## Folder structure
- `app.py` Streamlit dashboard
- `resume_parser.py` validate + extract PDF/DOCX text
- `text_cleaner.py` lowercase, remove contact details, keep C++/C#/.NET
- `skill_extractor.py` dictionary-based skill detection, grouped by category
- `job_matcher.py` TF-IDF, cosine similarity, ranking, skill gaps
- `roadmap_generator.py` rule-based weekly roadmap
- `data/` job_roles.csv, skill_dictionary.csv
- `sample_resumes/` anonymised sample resumes
- `tests/` test_cases.csv + run_tests.py (evaluation sheet)

## Responsible AI
Guidance only (no automatic hiring/rejection). Name, email, phone, gender, age, photo etc. are not scored.
Resumes are processed in memory and never stored. Scores are estimates; a missing keyword does not mean missing ability.

## Limitations
Keyword matching misses synonyms and unlisted skills; scanned (image) PDFs are not supported;
the role dataset is small and manually written.

## Future work
Sentence Transformers for semantic matching, spaCy, job-description upload, PDF report, FastAPI + Docker.
