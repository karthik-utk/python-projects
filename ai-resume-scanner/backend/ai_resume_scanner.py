from pydantic import BaseModel,Field
import fitz
from typing import Annotated
from google import genai
from google.genai import types
from fastapi import FastAPI, UploadFile, Form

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
    area : str = Field(description="the specific JD requirement/skill this entry addresses, not a generic category")
    tip : str = Field(description="a concrete example, project idea, or resource to close that specific gap — tied to area")

class ResumeEvaluation(BaseModel):
    ats_score: int
    score_justification: str = Field( description="Justify the score by stating how many required skills matched, naming the key matched skills, and identifying the important missing skills or qualifications.")
    parsed_profile : ParsedProfile
    strengths_weaknesses : StreWeakness
    reasoning : list[Reasoning] 
 
app = FastAPI()

async def extract_pdf(resume):
    contents : bytes = await resume.read()
    file_content = fitz.open(stream = contents,filetype = "pdf")

   
    full_text = "".join([page.get_text() for page in file_content])

    return full_text

def build_prompt(resume_content, des_text):

    return f'Evaluate the resume against the given job description like a real-world ATS/recruiter screener. Compare skills, experience, keywords, and qualifications, identify strengths and weaknesses, and assign an ATS score from 0–100 based only on the provided information and give a explanation (simple and short) for the ats score given based on the profile skills and count. Parse the resume into the requested ResumeEvaluation schema and return only the structured output; do not invent missing information; base every reasoning entry on an actual specific requirement from the job description that this resume lacks or partially meets — do not use generic categories, Contents : Resume content:{resume_content} job description :{des_text}'

def get_resume_score(prompt):
    try:
        client = genai.Client()

        response = client.models.generate_content(
            model = "gemini-3.5-flash",
            contents = prompt,
            config= types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ResumeEvaluation, 
            ),     
        )
        return response.text
    except Exception as e:
        raise RuntimeError(f'Error generating resume evaluation: {e}')


@app.post("/resume-description")
async def create_upload_file(resume: UploadFile, des_text: Annotated[str, Form()]) -> ResumeEvaluation:

    text = await extract_pdf(resume)
    prompt = build_prompt(text,des_text)
    json_data = get_resume_score(prompt)
    data = ResumeEvaluation.model_validate_json(json_data)

    return data