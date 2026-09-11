import streamlit as st
import requests
import plotly.graph_objects as go

url = "https://python-ai-resume-scanner.onrender.com/resume-description"

st.title("AI Resume scanner")

uploaded_resume = st.file_uploader("Upload your resume PDF", type="pdf")
job_desc = st.text_input("Enter job description")

is_form_invalid = not uploaded_resume or job_desc is None

if st.button("Scan",disabled=is_form_invalid):
    try:
        data = {"des_text": job_desc}
        files = {"resume": (uploaded_resume.name, uploaded_resume.read(), "application/pdf")}

        response = requests.post(url, data = data,files = files)

        result = response.json()

        ats_score = result["ats_score"]

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=ats_score, 
            title={"text": "ATS Optimization Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "steps": [
                    {"range": [0, 40], "color": "rgba(255, 68, 68, 0.2)"},
                    {"range": [40, 60], "color": "rgba(255, 165, 0, 0.2)"},
                    {"range": [60, 80], "color": "rgba(255, 214, 0, 0.2)"},
                    {"range": [80, 100], "color": "rgba(76, 175, 80, 0.2)"},
                ],
            },
        ))

        st.plotly_chart(fig)
        st.caption(result["score_justification"])

        st.subheader('Profile')
        st.write('Name: ',result["parsed_profile"]["name"])
        st.write('Skills: ',", ".join(result["parsed_profile"]["skills"]))

        for i,exp in enumerate(result["parsed_profile"]["experience"]):
            with st.expander(f"{i + 1}.Company: {exp["company"]} , View further details >"):
                st.write(f'Role: {exp["role"]}')
                st.write(f'Duration: {exp["duration"]}')
                st.write(f'Stipend: {exp["paid_or_not"]}')
                st.write(f'Learnings: {exp["learnings"]}')

        col1, col2 = st.columns(2)
        with col1:
            st.subheader('Strengths:')
            for stre in result["strengths_weaknesses"]["strengths"]:
                st.markdown(f"- {stre}")
        with col2:
            st.subheader('Weaknesses:')
            for we in result["strengths_weaknesses"]["weakness"]:
                st.markdown(f"- {we}")

        st.subheader('Tips to improve:')
        for r in result["reasoning"]:
            with st.expander(r["area"]):
                st.write(r["tip"])

    except Exception as e:
        st.error(str(e))
        st.stop()
else:
    st.write('Please upload you resume and job description to continue.')