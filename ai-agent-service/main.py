from fastapi import FastAPI, HTTPException # type: ignore
from pydantic import BaseModel # type: ignore
from typing import List, Dict, Optional
import ollama
import logging
import json

app = FastAPI(title="Luxembourg Job AI Agent")

class JobMatchRequest(BaseModel):
    jobs: List[Dict]
    candidate_profile: Dict

class ApplicationRequest(BaseModel):
    job: Dict
    candidate_profile: Dict

# Luxembourg-specific scoring weights
LUX_WEIGHTS = {
    "tech_stack": 0.35,
    "salary": 0.20,
    "languages": 0.15,
    "remote": 0.15,
    "company_sector": 0.15
}

SECTORS = ["Finance", "IT Services", "Space", "Government", "Consulting"]

@app.post("/match-and-score")
async def match_and_score(req: JobMatchRequest):
    """Score jobs based on Luxembourg market criteria"""
    scored_jobs = []
    
    for job in req.jobs:
        score = 0
        reasons = []
        
        # 1. Tech stack analysis (35%)
        job_tech = " ".join([job.get("description", ""), job.get("title", "")]).lower()
        candidate_skills = req.candidate_profile.get("skills", [])
        
        matched_skills = [s for s in candidate_skills if s.lower() in job_tech]
        tech_score = len(matched_skills) / max(len(candidate_skills), 1)
        score += tech_score * LUX_WEIGHTS["tech_stack"] * 100
        
        # 2. Salary check (20%)
        salary = job.get("salary", "")
        if "€" in salary and any(n.isdigit() for n in salary):
            # Extract number
            import re
            numbers = re.findall(r'\d+', salary)
            if numbers:
                min_salary = int(numbers[0])
                if min_salary >= 55000:
                    score += LUX_WEIGHTS["salary"] * 100
                    reasons.append(f"✅ Salary meets Luxembourg standard: €{min_salary:,}")
        
        # 3. Language match (15%)
        job_langs = job.get("languages", ["English"])
        candidate_langs = req.candidate_profile.get("languages", [])
        lang_score = len(set(job_langs) & set(candidate_langs)) / max(len(job_langs), 1)
        score += lang_score * LUX_WEIGHTS["languages"] * 100
        
        # 4. Remote work (15%)
        if job.get("remote") or "hybrid" in job.get("title", "").lower():
            score += LUX_WEIGHTS["remote"] * 100
            reasons.append("✅ Remote/hybrid available")
        
        # 5. Company sector (15%)
        company = job.get("company", "")
        if any(s in company for s in SECTORS):
            score += LUX_WEIGHTS["company_sector"] * 100
        
        scored_jobs.append({
            **job,
            "score": round(score, 2),
            "matched_skills": matched_skills,
            "reasons": reasons,
            "auto_apply": score >= 75
        })
    
    return {"scored_jobs": sorted(scored_jobs, key=lambda x: x["score"], reverse=True)}

@app.post("/generate-application")
async def generate_application(req: ApplicationRequest):
    """Generate tailored CV and motivation letter"""
    job = req.job
    profile = req.candidate_profile
    
    # Use local Ollama for GDPR compliance
    try:
        # Generate motivation letter
        prompt = f"""
        Write a professional motivation letter for {job['title']} at {job['company']}.
        Job: {job['description'][:500]}
        Candidate: {profile['experience']} years experience in {', '.join(profile['skills'][:5])}
        Tone: Professional, concise, Luxembourg market standard
        Language: {job.get('language', 'English')}
        Length: 250-300 words
        """
        
        response = ollama.chat(
            model="llama2",
            messages=[{"role": "user", "content": prompt}]
        )
        
        letter = response['message']['content']
        
        # Generate tailored CV summary
        cv_prompt = f"""
        Tailor this CV summary for Luxembourg market:
        Original: {profile['summary']}
        Target role: {job['title']}
        Key skills to emphasize: {', '.join(job.get('matched_skills', [])[:5])}
        """
        
        cv_response = ollama.chat(
            model="llama2",
            messages=[{"role": "user", "content": cv_prompt}]
        )
        
        return {
            "motivation_letter": letter,
            "tailored_summary": cv_response['message']['content'],
            "application_ready": True
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI generation failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="https://127.0.0.1", port=8000)