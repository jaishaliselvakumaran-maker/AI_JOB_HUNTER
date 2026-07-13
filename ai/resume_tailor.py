"""
ai/resume_tailor.py

AI Resume Tailor
"""

import os
import re
import config


class ResumeTailor:

    def clean(self, text):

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

        title = job.get(

            "title",

            ""

        )

        company = job.get(

            "company",

            ""

        )

        description = self.clean(

            job.get(

                "description",

                ""

            )

        )

        tailored = f"""

===================================================

TAILORED RESUME

===================================================


Target Company :

{company}


Target Role :

{title}


===================================================

ORIGINAL RESUME

===================================================

{resume}


===================================================

JOB DESCRIPTION

===================================================

{description[:4000]}

"""

        output_folder = config.OUTPUT_DIR / "tailored_resume"

        output_folder.mkdir(

            exist_ok=True

        )

        filename = (

            company.replace(" ", "_")

            +

            "_"

            +

            title.replace(" ", "_")

            +

            ".txt"

        )

        file_path = output_folder / filename

        with open(

            file_path,

            "w",

            encoding="utf-8"

        ) as f:

            f.write(

                tailored

            )

        return file_path