"""
ai/interview_preparation.py

AI Interview Preparation Generator
"""

import re
import config

from ai.gemini_service import GeminiService


class InterviewPreparation:

    def __init__(self):

        self.ai = GeminiService()

    def clean(self, text):

        if text is None:
            return ""

        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text)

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

            ""

        )

        title = job.get(

            "title",

            ""

        )

        description = self.clean(

            job.get(

                "description",

                ""

            )

        )

        prompt = f"""
You are an experienced FAANG interviewer.

Create a complete interview preparation guide.

Candidate Resume:

{resume}

======================================

Company

{company}

======================================

Role

{title}

======================================

Job Description

{description[:6000]}

======================================

Generate the following:

1. Company Overview

2. Role Summary

3. Top 10 HR Interview Questions

4. Top 10 Technical Interview Questions

5. Top 5 Situational / STAR Questions

6. Suggested Answers based ONLY on the candidate's resume

7. Skills to revise before interview

8. Possible weaknesses the interviewer may ask

9. Final Interview Tips

Do NOT invent fake experience.

Return a well formatted guide.
"""

        guide = self.ai.generate(

            prompt

        )

        folder = (

            config.OUTPUT_DIR

            /

            "interview_prep"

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

            title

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

                guide

            )

        print(

            f"✓ AI Interview Guide Created : {filename}"

        )

        return file_path