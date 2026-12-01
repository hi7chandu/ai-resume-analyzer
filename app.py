"""Module 7: Streamlit dashboard.  Run:  streamlit run app.py"""
import plotly.express as px
import streamlit as st

from resume_parser import validate_file, extract_text
from text_cleaner import clean_text
from skill_extractor import load_skill_dictionary, extract_skills
from job_matcher import load_roles, rank_roles
from roadmap_generator import generate_roadmap

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI Resume Analyzer & Job Recommendation System")
st.caption("For learning guidance only - match scores are estimates, not recruiter decisions.")


@st.cache_data
def load_data():
    return load_skill_dictionary(), load_roles()


skill_df, roles_df = load_data()

with st.sidebar:
    st.header("1. Upload resume")
    uploaded = st.file_uploader("PDF or DOCX (max 5 MB)", type=["pdf", "docx"])
    st.header("2. Target role")
    target = st.selectbox("Choose a role", roles_df["role"].tolist())
    st.info("Your resume is processed in memory and is not stored.")

if not uploaded:
    st.write("👈 Upload a resume in the sidebar to begin.")
    st.stop()

ok, msg = validate_file(uploaded.name, uploaded.size)
if not ok:
    st.error(msg)
    st.stop()

st.success(f"Uploaded: {uploaded.name}")

try:
    raw = extract_text(uploaded.getvalue(), uploaded.name)
except Exception as e:
    st.error(f"Could not read this file: {e}")
    st.stop()

if len(raw.strip()) < 50:
    st.warning("Very little text found. Scanned/image resumes are not supported.")
    st.stop()

clean = clean_text(raw)
found, by_cat = extract_skills(clean, skill_df)
ranking = rank_roles(clean, found, roles_df)
row = ranking[ranking["Role"] == target].iloc[0]

c1, c2, c3 = st.columns(3)
c1.metric("Target role", target)
c2.metric("Match score", f"{row['Match Score']}%")
c3.metric("Skills found", len(found))

st.subheader("🧩 Extracted skills")
if found:
    for cat, skills in by_cat.items():
        st.markdown(f"**{cat}:** " + ", ".join(skills))
else:
    st.write("No skills from the dictionary were detected.")

st.subheader("📊 Match score for every role")
fig = px.bar(ranking, x="Match Score", y="Role", orientation="h", range_x=[0, 100], text="Match Score")
fig.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig, use_container_width=True)

st.subheader("🏆 Top 3 recommended roles")
for i, r in ranking.head(3).iterrows():
    st.write(f"{i + 1}. **{r['Role']}** - {r['Match Score']}%")

left, right = st.columns(2)
with left:
    st.subheader(f"✅ Skills matched for {target}")
    st.write(", ".join(row["Matched"]) or "None yet")
with right:
    st.subheader(f"❌ Missing skills for {target}")
    st.write(", ".join(row["Missing"]) or "You cover every listed skill!")

roadmap = generate_roadmap(row["Missing"])
st.subheader("🗺️ Learning roadmap")
if roadmap:
    for step in roadmap:
        st.write("- " + step)
else:
    st.write("Nothing missing - try building a project for this role.")

st.caption("A missing keyword does not always mean missing ability - it may just not be written on the resume.")

report = [f"AI RESUME ANALYSIS REPORT", f"Target Role: {target}", f"Resume Match Score: {row['Match Score']}%", "",
          "Skills Found:"] + [f"- {s}" for s in found] + ["", "Missing Skills:"] + [f"- {s}" for s in row["Missing"]] + \
         ["", "Recommended Roles:"] + [f"{i + 1}. {r['Role']} - {r['Match Score']}%" for i, r in ranking.head(3).iterrows()] + \
         ["", "Suggested Roadmap:"] + roadmap + ["", "Note: scores are estimates for guidance, not hiring decisions."]
st.download_button("⬇️ Download analysis report", "\n".join(report), file_name="resume_analysis_report.txt")
