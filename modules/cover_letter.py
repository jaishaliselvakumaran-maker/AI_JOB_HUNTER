"""
modules/cover_letter.py

Generates a customized cover letter
"""

import config
from pathlib import Path


class CoverLetterGenerator:

    def generate(self, job):

        company = job.get(
            "company",
            "Company"
        )

        role = job.get(
            "title",
            "Role"
        )

        location = job.get(
            "location",
            ""
        )

        match_score = job.get(
            "match_score",
            0
        )

        ats_score = job.get(
            "resume_score",
            0
        )

        letter = f"""
Dear Hiring Manager,

I am excited to apply for the position of {role} at {company}.

I recently completed my MBA in Business Analytics and currently work as a Key Account Manager at Seven Fincorp, where I manage key client relationships, EV deployment operations, stakeholder coordination, and business growth initiatives.

My experience includes:

• Key Account Management
• Operations Management
• Stakeholder Management
• Fleet & EV Operations
• Business Analytics
• Excel, SQL, Python and Power BI

Your opportunity closely matches my experience and career goals.

AI Match Score : {match_score}%

ATS Resume Score : {ats_score}%

I am confident that my analytical thinking, communication skills, and operational experience will allow me to contribute effectively to your organization.

Thank you for your time and consideration.

Sincerely,

Jaishali Selvakumaran
Email: jaishaliselvakumaran@gmail.com
"""

        output_folder = config.OUTPUT_DIR / "cover_letters"

        output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        safe_company = company.replace("/", "-").replace("\\", "-")
        safe_role = role.replace("/", "-").replace("\\", "-")

        filename = f"{safe_company}_{safe_role}.txt"

        file_path = output_folder / filename

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(letter)

        return file_path