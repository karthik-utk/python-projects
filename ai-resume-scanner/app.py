from pydantic import BaseModel
from fastapi import FastAPI, UploadFile

class Experience(BaseModel):
    company : str
    role: str
    paid_or_not: bool
    duration: str
    learnings: str

class ParsedProfile(BaseModel):
    name : str
    skills: list[str]
    experience : list[Experience]
    competitons : list[str]
    other : list[str]

class StreWeakness(BaseModel):
    strengths : list[str]
    weakness : list[str]

class Reasoning(BaseModel):
    area : str
    tip : str

class ResumeEvaluation(BaseModel):
    ats_score: int
    parsed_profile : ParsedProfile
    strengths_weaknesses : StreWeakness
    reasoning : list[Reasoning] 
 
app = FastAPI()

@app.post("/resume-description")
async def create_upload_file(resume: UploadFile, des_text) -> ResumeEvaluation:
    return ResumeEvaluation(
        ats_score=85,
        parsed_profile=ParsedProfile(
            name="John Doe",
            skills=["Python", "FastAPI"],
            experience=[Experience(
                company = "xyz",
                role = "yy",
                paid_or_not= True,
                duration= "6 Months",
                learnings="aaa" ,
            )],
            competitons = ["xyy"],
            other = ["aaa"],
        ),
        strengths_weaknesses= StreWeakness(
            strengths=["Strong Python skills"],
            weakness=["Limited experience"],
        ),
        reasoning=[
            Reasoning(
                area="ATS",
                tip="Good keyword alignment",
            ),
            Reasoning(
                area="Experience",
                tip="Relevant experience detected",
            ),
        ]
    )


   
