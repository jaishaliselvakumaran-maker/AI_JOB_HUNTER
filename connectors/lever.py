"""
connectors/lever.py

Lever Job Connector
"""

import requests
from connectors.base_connector import BaseConnector

class LeverConnector:


    def __init__(self):

        self.companies = [

            "netflix",
            "spotify",
            "canva",
            "notion",
            "discord",
            "rippling",
            "ramp",
            "deel",
            "brex",
            "gusto"

        ]


    def fetch_jobs(self):

        jobs = []


        for company in self.companies:

            try:

                url = (
                    f"https://api.lever.co/v0/postings/"
                    f"{company}?mode=json"
                )


                response = requests.get(
                    url,
                    timeout=20
                )


                if response.status_code != 200:
                    continue


                data = response.json()


                for job in data:


                    jobs.append({

                        "company":
                            company.title(),


                        "title":
                            job.get(
                                "text",
                                ""
                            ),


                        "location":
                            job.get(
                                "categories",
                                {}
                            ).get(
                                "location",
                                ""
                            ),


                        "experience":
                            "",


                        "apply_link":
                            job.get(
                                "hostedUrl",
                                ""
                            ),


                        "source":
                            "Lever"

                    })


            except Exception as e:

                print(
                    f"{company}: {e}"
                )


        return jobs