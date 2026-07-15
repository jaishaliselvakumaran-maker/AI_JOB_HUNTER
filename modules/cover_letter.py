"""
modules/cover_letter.py

Gemini AI Cover Letter Generator
"""

import re
import config

from ai.gemini_service import GeminiService


class CoverLetterGenerator:

    def __init__(self):

        self.ai = GeminiService()

    def clean(self, text):

        if text is None:
            return ""

        text = re.sub(
            r"<[^>]+>",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text

    def generate(self, job):

        with open(

            "resume/master_resume.txt",

            "r",

            encoding="utf-8"

        ) as f:

            resume = f.read()

        company = job.get(

            "company",

            "Company"

        )

        role = job.get(

            "title",

            "Role"

        )

        description = self.clean(

            job.get(

                "description",

                ""

            )

        )

        match_score = job.get(

            "match_score",

            0

        )

        ats_score = job.get(

            "resume_score",

            0

        )

        prompt = f"""
You are a professional HR recruiter and career coach.

Write a one-page professional cover letter.

Rules:

- Use ONLY the information available in the resume.
- Never invent fake experience.
- Never invent fake companies.
- Never invent fake projects.
- Mention why the candidate is suitable.
- Mention transferable skills.
- Keep it ATS friendly.
- Make it professional and natural.

Candidate Resume

{resume}

--------------------------------------------

Company

{company}

--------------------------------------------

Role

{role}

--------------------------------------------

ATS Resume Score

{ats_score}%

--------------------------------------------

Job Match Score

{match_score}%

--------------------------------------------

Job Description

{description[:6000]}

Return ONLY the final cover letter.
"""

        letter = self.ai.generate(

            prompt

        )

        folder = (

            config.OUTPUT_DIR

            /

            "cover_letters"

        )

        folder.mkdir(

            parents=True,

            exist_ok=True

        )

        safe_company = (

            company

            .replace("/", "-")

            .replace("\\", "-")

            .replace(" ", "_")

        )

        safe_role = (

            role

            .replace("/", "-")

            .replace("\\", "-")

            .replace(" ", "_")

        )

        filename = (

            safe_company

            +

            "_"

            +

            safe_role

            +

            ".txt"

        )

        file_path = (

            folder

            /

            filename

        )

        with open(

            file_path,

            "w",

            encoding="utf-8"

        ) as f:

            f.write(

                letter

            )

        print(

            f"✓ AI Cover Letter Created : {filename}"

        )

        return file_path