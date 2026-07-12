"""
reports/excel.py

Creates AI ranked job report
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


                "Match Score":
                    str(
                        job.get(
                            "match_score",
                            0
                        )
                    )
                    + "%",


                "Why This Matches":

                    job.get(
                        "match_reason",
                        "Not analysed"
                    ),


                "Apply Link":
                    job.get(
                        "apply_link",
                        ""
                    ),


                "Resume Keywords":

                    "Account Management, "
                    "Operations, "
                    "Partner Management, "
                    "Deployment, "
                    "Customer Success",


                "Technical Skills":

                    "Excel, SQL, Python, "
                    "CRM, Data Analysis"

            })


        df = pd.DataFrame(data)



        file_path = (

            config.OUTPUT_DIR

            /

            "AI_Job_Report.xlsx"

        )



        df.to_excel(

            file_path,

            index=False

        )



        print(

            "\nExcel Created:"

        )


        print(

            file_path

        )



        return file_path