from profile import PROFILE


class JobMatcher:

    def calculate(self, job):

        text = (

            job["title"]

            +

            " "

            +

            job.get("description","")

        ).lower()

        score = 0

        matched = []

        for skill in PROFILE["skills"]:

            if skill.lower() in text:

                score += 8

                matched.append(skill)

        if score > 100:

            score = 100

        return {

            "score": score,

            "matched": matched

        }