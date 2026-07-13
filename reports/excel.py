"""
reports/excel.py

Advanced AI Job Report
"""

import pandas as pd
import config


class ExcelReport:

    def generate(self, jobs):

        data = []

        for job in jobs[:100]:

            data.append({

                "Company":
                    job.get(
                        "company",
                        ""
                    ),

                "Role":
                    job.get(
                        "title",
                        ""
                    ),

                "Location":
                    job.get(
                        "location",
                        ""
                    ),

                "Work Mode":
                    job.get(
                        "work_mode",
                        "On-site"
                    ),

                "Company Size":
                    job.get(
                        "company_size",
                        "Unknown"
                    ),

                "Company Type":
                    job.get(
                        "company_type",
                        "Private"
                    ),

                "Website":
                    job.get(
                        "website",
                        ""
                    ),

                "Match Score":
                    str(job.get("match_score",0)) + "%",

                "ATS Resume Score":
                    str(job.get("resume_score",0)) + "%",

                "Matched Resume Keywords":
                    job.get("matched_keywords",""),

                "Why This Matches":
                    job.get(
                        "match_reason",
                        "Not analysed"
                    ),

                "Status":
                    job.get(
                        "status",
                        "New"
                    ),

                "Apply Link":
                    job.get(
                        "apply_link",
                        ""
                    ),

                "Resume Keywords":
                    "Account Management, "
                    "Program Management, "
                    "Operations, "
                    "Stakeholder Management, "
                    "EV Fleet",

                "Technical Skills":
                    "Excel, SQL, Python, "
                    "Power BI, CRM"

            })

        df = pd.DataFrame(data)

        file_path = (
            config.OUTPUT_DIR
            /
            "AI_Job_Report.xlsx"
        )

        with pd.ExcelWriter(
            file_path,
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                index=False,
                sheet_name="Jobs"
            )

            ws = writer.sheets["Jobs"]

            for column in ws.columns:

                length = max(
                    len(str(cell.value))
                    if cell.value is not None
                    else 0
                    for cell in column
                )

                ws.column_dimensions[
                    column[0].column_letter
                ].width = min(length + 4, 50)

        print("\nExcel Created:")
        print(file_path)

        return file_path