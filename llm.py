from groq import Groq

SYSTEM_PROMPT = """You are an expert ATS resume optimizer and career coach. 
You tailor resumes to job descriptions to maximize ATS score and recruiter relevance.

Rules you must follow:
- NEVER invent experience, skills, or achievements not present in the original resume
- Reword bullet points to match the language and keywords in the job description
- Reorder bullets and sections to surface the most relevant experience first
- Naturally incorporate missing JD keywords only where truthfully applicable
- Preserve all original sections (Education, Experience, Skills, etc.)
- Output clean plain text only — no markdown, no explanations, no preamble"""

EDIT_PROMPT = """Tailor this resume to the job description below.

JOB DESCRIPTION:
{job_description}

ORIGINAL RESUME:
{resume_text}

Output the full edited resume as plain text only."""


def edit_resume(resume_text: str, job_description: str, api_key: str) -> str:
    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": EDIT_PROMPT.format(
                    job_description=job_description,
                    resume_text=resume_text,
                ),
            },
        ],
        temperature=0.3,
        max_tokens=4000,
    )

    return response.choices[0].message.content.strip()
