"""Module 4 + 5 + 6: job-role dataset, TF-IDF/cosine matching, skill-gap analysis."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

W_SKILL, W_TFIDF = 0.7, 0.3   # score = 70% skill coverage + 30% text similarity


def load_roles(path="data/job_roles.csv"):
    df = pd.read_csv(path)
    df["skills"] = df["required_skills"].apply(lambda s: [x.strip() for x in s.split("|")])
    return df


def rank_roles(clean_resume: str, found_skills, roles_df: pd.DataFrame) -> pd.DataFrame:
    """Score every role (0-100) and return them sorted high -> low."""
    role_docs = (roles_df["skills"].apply(lambda s: " ".join(s)) + " " + roles_df["description"]).str.lower().tolist()
    vec = TfidfVectorizer(token_pattern=r"[a-z0-9+#.\-]+", ngram_range=(1, 2))
    matrix = vec.fit_transform(role_docs + [clean_resume])
    sims = cosine_similarity(matrix[-1], matrix[:-1]).flatten()

    found = {s.lower() for s in found_skills}
    rows = []
    for (_, r), sim in zip(roles_df.iterrows(), sims):
        req = r["skills"]
        matched = [s for s in req if s.lower() in found]
        coverage = len(matched) / len(req)
        score = 100 * (W_SKILL * coverage + W_TFIDF * min(1.0, sim * 3))  # *3: resumes are long, role text short
        rows.append({"Role": r["role"], "Match Score": round(score, 1),
                     "Skill Coverage %": round(coverage * 100, 1),
                     "Matched": matched, "Missing": [s for s in req if s not in matched]})
    return pd.DataFrame(rows).sort_values("Match Score", ascending=False).reset_index(drop=True)
