# =========================================
# Job Skill Analyzer & Market Insights
# =========================================
# Scrapes job postings from RapidAPI JSearch
# Extracts skills using NLP
# Provides CSV/JSON output + Streamlit dashboard
# =========================================

import requests
import pandas as pd
import re
import spacy
import json
from collections import Counter

# -------------------------
# Configuration
# -------------------------
API_URL = "https://jsearch.p.rapidapi.com/search"
API_KEY = "8891a97b06mshbb143ec1221b7a1p1e5968jsn182c08ef424f"  # Replace with your key
QUERY = "Python Developer"
LOCATION = "Dublin"
NUM_PAGES = 3  # Can scrape more pages for bigger dataset

# Skills list (can expand)
SKILLS = [
    "Python", "SQL", "AWS", "Docker", "Linux", "Java", "Git", "Azure",
    "React", "Flask", "SpringBoot", "Kubernetes", "Jenkins"
]

# Initialize NLP model
nlp = spacy.load("en_core_web_sm")

# -------------------------
# Helper Functions
# -------------------------


def fetch_jobs(page=1):
    """Fetch jobs from API"""
    querystring = {
        "query": QUERY,
        "location": LOCATION,
        "num_pages": str(page)
    }
    headers = {
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }
    response = requests.get(API_URL, headers=headers, params=querystring)
    if response.status_code == 200:
        return response.json().get("data", [])
    else:
        print(f"Error: {response.status_code}")
        return []


def extract_skills(description):
    """Extract skills from job description using NLP + keyword match"""
    description = str(description)
    doc = nlp(description)
    found_skills = []
    for token in doc:
        for skill in SKILLS:
            if re.search(rf"\b{skill}\b", token.text, re.IGNORECASE):
                found_skills.append(skill)
    return list(set(found_skills))


# -------------------------
# Data Collection
# -------------------------
all_jobs = []
for page in range(1, NUM_PAGES+1):
    jobs = fetch_jobs(page)
    for job in jobs:
        job_dict = {
            "title": job.get("job_title"),
            "company": job.get("employer_name"),
            "location": job.get("job_city"),
            "description": job.get("job_description"),
            "date_posted": job.get("job_posted_at_datetime_utc"),
            "url": job.get("job_apply_link")
        }
        job_dict["skills"] = extract_skills(job_dict["description"])
        all_jobs.append(job_dict)

# -------------------------
# Save Outputs
# -------------------------
df = pd.DataFrame(all_jobs)
df.to_csv("jobs_output.csv", index=False)
df.to_json("jobs_output.json", orient="records", indent=4)
print(f"Saved {len(all_jobs)} jobs to CSV and JSON")

# -------------------------
# Skills Analysis
# -------------------------
skill_counter = Counter()
for skills in df["skills"]:
    skill_counter.update(skills)

top_skills = skill_counter.most_common()
print("\nTop Skills in These Jobs:")
for skill, count in top_skills:
    print(f"{skill}: {count}")

# Optional: You can create a Streamlit dashboard for visualization
# Save this as dashboard.py and run: streamlit run dashboard.py
