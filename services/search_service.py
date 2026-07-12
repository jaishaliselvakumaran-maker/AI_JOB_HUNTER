"""
services/search_service.py

Filters collected jobs based on user's target roles.
"""

import config


class SearchService:

    def __init__(self):
        self.target_roles = config.JOB_TITLES
        self.keywords = config.KEYWORDS


    def is_relevant(self, job):

        title = job.get("title", "").lower()

        for role in self.target_roles:

            if role.lower() in title:
                return True

        for keyword in self.keywords:

            if keyword.lower() in title:
                return True

        return False


    def filter_jobs(self, jobs):

        filtered_jobs = []

        for job in jobs:

            if self.is_relevant(job):

                filtered_jobs.append(job)

        return filtered_jobs