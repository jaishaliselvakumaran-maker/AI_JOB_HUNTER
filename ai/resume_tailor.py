"""
ai/resume_tailor.py

Gemini AI Resume Optimizer
"""

import re
import config

from ai.gemini_service import GeminiService


class ResumeTailor:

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
You are an expert ATS Resume Writer.

Your task is to optimize my resume according to the job description.

Rules:

1. Never invent fake experience.

2. Never add fake companies.

3. Never add fake projects.

4. Improve wording.

5. Increase ATS friendliness.

6. Highlight relevant skills.

7. Keep the resume professional.

8. Return ONLY the optimized resume.

==================================

TARGET COMPANY

{company}

==================================

TARGET ROLE

{title}

==================================

JOB DESCRIPTION

{description[:6000]}

==================================

CURRENT RESUME

{resume}

"""

        optimized_resume = self.ai.generate(

            prompt

        )

        folder = (

            config.OUTPUT_DIR

            /

            "optimized_resume"

        )

        folder.mkdir(

            parents=True,

            exist_ok=True

        )

        filename = (

            company.replace(

                " ",

                "_"

            )

            +

            "_"

            +

            title.replace(

                " ",

                "_"

            )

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

                optimized_resume

            )

        print(

            f"✓ AI Optimized Resume Created : {filename}"

        )

        return file_path