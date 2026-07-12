"""
services/job_ranker.py

AI based job matching system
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



    def calculate_score(self, job):


        title = job.get(
            "title",
            ""
        ).lower()


        description = job.get(
            "description",
            ""
        ).lower()



        combined_text = (
            title
            +
            " "
            +
            description
        )


        score = 0

        matched = []



        # Skill matching

        for skill in self.skills:


            if skill in combined_text:

                score += 6

                matched.append(
                    skill.title()
                )



        # Role matching

        for role in self.roles:


            if role in combined_text:

                score += 8

                matched.append(
                    role.title()
                )



        # Early career friendly boost

        if any(

            word in title

            for word in [

                "associate",

                "coordinator",

                "specialist",

                "manager"

            ]

        ):

            score += 5



        if score > 100:

            score = 100



        job["match_score"] = score


        job["match_reason"] = (

            ", ".join(
                list(
                    set(matched)
                )
            )

            if matched

            else "General match"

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

            x.get(
                "match_score",
                0
            ),

            reverse=True

        )


        return ranked