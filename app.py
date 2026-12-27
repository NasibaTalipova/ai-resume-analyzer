"""Transparent job-description keyword coverage demo, not an applicant decision tool."""
import re
from fastapi import FastAPI
from pydantic import BaseModel, Field
app=FastAPI(title="Resume Skill Coverage",version="0.1.0")
SKILLS=("python","java","javascript","typescript","sql","react","next.js","fastapi","git","linux","docker","kubernetes","opencv","pandas","machine learning","cybersecurity","rest api","postgresql")
class Input(BaseModel):
    resume: str=Field(min_length=1,max_length=30000)
    job: str=Field(min_length=1,max_length=30000)
def present(text,skill): return bool(re.search(r"(?<![\w])"+re.escape(skill)+r"(?![\w])",text.casefold()))
def compare(resume,job):
    required=[s for s in SKILLS if present(job,s)]
    matched=[s for s in required if present(resume,s)]
    return {"identified_job_skills":required,"matched":matched,"missing":[s for s in required if s not in matched],"coverage_pct":round(100*len(matched)/len(required),1) if required else None}
@app.post("/analyze")
def analyze(data:Input): return compare(data.resume,data.job)
@app.get("/health")
def health(): return {"status":"ok"}
