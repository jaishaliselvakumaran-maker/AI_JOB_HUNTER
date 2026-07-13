import requests
from connectors.base_connector import BaseConnector

class WorkdayConnector:

    def __init__(self):
        self.name = "Workday"

        # Add company career pages here
        self.urls = [
            # Example:
            # "https://company.wd1.myworkdayjobs.com/Careers"
        ]

    def search_jobs(self):

        jobs = []

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        for url in self.urls:

            try:

                response = requests.get(
                    url,
                    headers=headers,
                    timeout=20
                )

                if response.status_code != 200:
                    continue

                data = response.json()

                for job in data.get("jobPostings", []):

                    jobs.append({

                        "company": data.get(
                            "company",
                            "Unknown"
                        ),

                        "title": job.get(
                            "title",
                            ""
                        ),

                        "location": job.get(
                            "locationsText",
                            ""
                        ),

                        "description": "",

                        "apply_link":
                            url.rstrip("/")
                            + "/job/"
                            + job.get(
                                "externalPath",
                                ""
                            ),

                        "source": "Workday"

                    })

            except Exception:
                pass

        print(
            f"[SUCCESS] WorkdayConnector returned {len(jobs)} jobs."
        )

        return jobs