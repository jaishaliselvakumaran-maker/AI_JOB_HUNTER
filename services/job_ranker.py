"""
services/job_ranker.py

Advanced AI Job Ranking
"""

from profile import PROFILE


class JobRanker:

    def __init__(self):

        self.skills = [
            skill.lower()
            for skill in PROFILE["skills"]
        ]

        self.roles = [
            role.lower()
            for role in PROFILE["roles"]
        ]

        self.priority_companies = [

            "google",
            "amazon",
            "microsoft",
            "meta",
            "apple",
            "uber",
            "openai",
            "atlassian",
            "stripe",
            "canva",
            "tesla",
            "nvidia",
            "flipkart",
            "swiggy",
            "zomato"

        ]

    def calculate_score(self, job):

        title = job.get(
            "title",
            ""
        ).lower()

        description = job.get(
            "description",
            ""
        ).lower()

        company = job.get(
            "company",
            ""
        ).lower()

        combined = title + " " + description

        score = 0

        matched = []

        # -------------------
        # Skills
        # -------------------

        for skill in self.skills:

            if skill in combined:

                score += 6

                matched.append(skill.title())

        # -------------------
        # Roles
        # -------------------

        for role in self.roles:

            if role in combined:

                score += 8

                matched.append(role.title())

        # -------------------
        # Preferred companies
        # -------------------

        if company in self.priority_companies:

            score += 12

        # -------------------
        # Early Career
        # -------------------

        early_roles = [

            "associate",
            "specialist",
            "coordinator",
            "manager",
            "analyst",
            "program",
            "operations",
            "account"

        ]

        if any(word in title for word in early_roles):

            score += 8

        # -------------------
        # Resume Score
        # -------------------

        resume_score = job.get(
            "resume_score",
            0
        )

        score += int(resume_score * 0.35)

        score = min(score, 100)

        job["match_score"] = score

        job["match_reason"] = (

            ", ".join(
                sorted(
                    list(
                        set(matched)
                    )
                )
            )

            if matched

            else "General Match"

        )

        return job

    def rank_jobs(self, jobs):

        ranked = []

        for job in jobs:

            ranked.append(

                self.calculate_score(
                    job
                )

            )

        ranked.sort(

            key=lambda x:

            (

                x.get(
                    "match_score",
                    0
                ),

                x.get(
                    "resume_score",
                    0
                )

            ),

            reverse=True

        )

        return ranked