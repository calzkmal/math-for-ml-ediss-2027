from pathlib import Path
import json
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "learner" / "dashboard-data.json"
st.set_page_config(page_title="Bismillah 2027 Learning OS", page_icon="📚", layout="wide")
with DATA.open(encoding="utf-8") as f:
    data = json.load(f)
st.title("Bismillah 2027 — AI/ML Learning OS")
st.caption("Read-only dashboard. Markdown files remain the learning record.")
a,b,c,d = st.columns(4)
a.metric("Progress", f'{data["overall_progress_percent"]}%')
b.metric("Weekly hours", data["learner"]["weekly_hours"])
c.metric("Current status", data["current"]["status"])
d.metric("Assessment", data["current"]["assessment_status"])
st.progress(data["overall_progress_percent"] / 100)
st.subheader(data["current"]["phase"])
st.write(data["current"]["lesson"])
st.info("Next: complete Lesson 01 practice, reflection, and checkpoint.")
st.subheader("Curriculum")
for m in data["modules"]:
    st.write(f'**{m["name"]}** · Weeks {m["weeks"]} · {m["status"]}')
st.subheader("Mastery evidence")
st.write(data["mastery"] or "No mastery evidence recorded yet.")
st.subheader("Recent assessments")
st.write(data["recent_assessments"] or "No assessments recorded yet.")
