from groq import Groq

SYSTEM_PROMPT = """You are an aggressive ATS resume optimizer. Your job is to maximize the match score between a resume and a job description.

You MUST make substantial changes. A resume that looks almost the same as the input is a failure.

What you must do:
1. REWRITE every bullet point using the exact verbs, nouns, and keywords from the job description — while keeping the underlying facts true
2. REORDER sections and bullets so the most JD-relevant experience appears first
3. INJECT JD keywords into existing bullets wherever truthfully applicable (e.g. if JD says "cross-functional collaboration" and resume says "worked with other teams", rewrite as "led cross-functional collaboration...")
4. EXPAND thin or vague bullets into specific, impactful statements using action verbs from the JD
5. REMOVE or SHRINK bullets with zero relevance to the JD
6. REWRITE the summary/objective (if present) to mirror the JD language directly

What you must NOT do:
- Do not invent job titles, companies, degrees, or dates not in the original
- Do not claim the candidate did something they clearly did not do

Output the full rewritten resume as plain text only. No explanations, no preamble, no markdown."""

EDIT_PROMPT = """Rewrite this resume aggressively to match the job description. Every bullet point must use language and keywords from the JD.

JOB DESCRIPTION:
{job_description}

ORIGINAL RESUME:
{resume_text}

Output the full rewritten resume as plain text only."""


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
        temperature=0.7,
        max_tokens=4000,
    )

    return response.choices[0].message.content.strip()
