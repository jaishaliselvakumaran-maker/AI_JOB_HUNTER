import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

import streamlit as st
import sqlite3
import config

st.set_page_config(
    page_title="AI Job Hunter",
    layout="wide"
)

st.title("🚀 AI Job Hunter Dashboard")

conn = sqlite3.connect(config.DATABASE_FILE)

jobs = conn.execute("SELECT * FROM jobs").fetchall()
applications = conn.execute("""
CREATE TABLE IF NOT EXISTS applications(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company TEXT,
    role TEXT,
    status TEXT,
    applied_date TEXT,
    followup_date TEXT,
    notes TEXT
)
""")

apps = conn.execute("SELECT * FROM applications").fetchall()

st.metric("Jobs", len(jobs))
st.metric("Applications", len(apps))

st.subheader("Jobs")

st.dataframe(
    jobs,
    use_container_width=True
)

st.subheader("Applications")

st.dataframe(
    apps,
    use_container_width=True
)

conn.close()