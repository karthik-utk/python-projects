from typing import Annotated

from fastapi import FastAPI, UploadFile

app = FastAPI()

@app.post("/resume-description")
async def create_upload_file(resume: UploadFile,des_text):
    return {
    'ats_score': 'number (0-100)',
    'parsed_profile': {
        'name': 'string',
        'skills': ['string'],
        'experience': [{'company', 'role', 'paid_or_not', 'duration', 'learnings'}],
        'competitions': ['string'],
        'others': ['string']
    },
    'stre_weak': {'stre':[],'wea' :[]},
    'reasoning': [{'Area':'','tip':''}]
    }