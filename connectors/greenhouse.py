"""
connectors/greenhouse.py

Greenhouse Job Connector
"""

import requests


class GreenhouseConnector:

    def __init__(self):

        self.boards = [

            "stripe",
            "datadog",
            "cloudflare",
            "discord",
            "coinbase",
            "dropbox",
            "mongodb",
            "scaleai",
            "cockroachlabs",
            "rubrik",
            "loom",
            "affirm",
            "notion",
            "figma"

        ]

    def fetch_jobs(self):

        jobs = []

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        for company in self.boards:

            try:

                url = (
                    f"https://boards-api.greenhouse.io/v1/"
                    f"boards/{company}/jobs?content=true"
                )

                response = requests.get(
                    url,
                    headers=headers,
                    timeout=20
                )

                if response.status_code != 200:
                    continue

                data = response.json()

                for job in data.get("jobs", []):

                    description = job.get(
                        "content",
                        ""
                    )

                    if description is None:
                        description = ""

                    jobs.append({

                        "company":
                            company.title(),

                        "title":
                            job.get(
                                "title",
                                ""
                            ),

                        "location":
                            job.get(
                                "location",
                                {}
                            ).get(
                                "name",
                                ""
                            ),

                        "description":
                            description,

                        "apply_link":
                            job.get(
                                "absolute_url",
                                ""
                            ),

                        "source":
                            "Greenhouse"

                    })

            except Exception as e:

                print(
                    f"[Greenhouse Error] {company}: {e}"
                )

        print(
            f"Greenhouse Jobs Found: {len(jobs)}"
        )

        return jobs