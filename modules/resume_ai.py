from profile import PROFILE


class ResumeAI:


    def analyze_job(self, job):

        text = (
            job.get("title","")
            +
            " "
            +
            job.get("description","")
        ).lower()


        matched=[]
        missing=[]


        for skill in PROFILE["skills"]:

            if skill.lower() in text:
                matched.append(skill)

            else:
                missing.append(skill)


        score = int(
            (len(matched) /
            len(PROFILE["skills"]))
            *100
        )


        return {

            "score":score,

            "matched_skills":matched,

            "missing_skills":missing

        }