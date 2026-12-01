"""Module 3: controlled-dictionary skill extraction."""
import re
import pandas as pd


def load_skill_dictionary(path="data/skill_dictionary.csv"):
    df = pd.read_csv(path)
    df["aliases"] = df["aliases"].fillna("").apply(lambda s: [a.strip() for a in s.split("|") if a.strip()])
    return df


def _pattern(alias: str):
    # custom word boundaries so c++, c#, .net, node.js work properly
    return re.compile(r"(?<![a-z0-9+#.])" + re.escape(alias.lower()) + r"(?![a-z0-9+#])")


def extract_skills(clean_text: str, skill_df: pd.DataFrame):
    """Return {category: [skills found]} and a flat list of found skills."""
    found, by_category = [], {}
    for _, row in skill_df.iterrows():
        names = set(row["aliases"]) | {row["skill"].lower()}
        if any(_pattern(n).search(clean_text) for n in names):
            found.append(row["skill"])
            by_category.setdefault(row["category"], []).append(row["skill"])
    return found, by_category
