## AI Resume Scanner

🔗 **[Try it live](https://python-ai-resume-scanner.streamlit.app/)**
🔗 **[Backend server](https://python-ai-resume-scanner.onrender.com)**

An AI Resume Scanner that takes your resume PDF and job description to give you an ATS score and tips to improve your resume based on your profile's skill set.

## Screenshot
<p align="center"> <img src="demo.png" alt="Application Screenshot" width="800"> </p>

## Tech Stack

1. Frontend:
    - Streamlit

2. Backend:
    - FastAPI
    - Gemini API
    - Pydantic
## Local Setup
If you only want to run the Streamlit frontend locally:

1. Clone the repo.  
2. Navigate to the frontend folder:
        `cd frontend`
3. Install the frontend dependencies:
    `pip install -r requirements.txt`

You do not need a Gemini API key to run the frontend because it connects to the live backend deployed on Render.

## How to Run

Requires Python 3.10 or newer.

**Web version (Streamlit):**

1. From the frontend folder, run:
    `streamlit run app.py`

The Streamlit app automatically connects to the live backend on Render, so you do not need to run the FastAPI backend or provide your own Gemini API key.

## How It Works
1. It takes the user's resume, job description, and extracts information using the PyMuPDF library.
2. It then sends both the resume details and job description to the Gemini AI model and receives a structured output using a Pydantic model.
3. It uses Plotly and Streamlit to display the output in a structured way.

## Running the Backend Locally

If you want to run the FastAPI backend locally:

1. Navigate to the backend folder:
    `cd backend`

2. Install the backend dependencies:
    `pip install -r requirements.txt`

3. Set your Gemini API key as an environment variable:
Mac/Linux:
    `export GEMINI_API_KEY="your_key_here"`

Windows PowerShell:
    `$env:GEMINI_API_KEY="your_key_here"`

4. Start the FastAPI server using:
    `uvicorn ai_resume_scanner:app --reload`

You will need your own Gemini API key to run the backend locally.