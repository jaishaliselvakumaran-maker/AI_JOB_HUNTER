"""
services/resume_matcher.py

Advanced Resume Matcher
"""

import re


class ResumeMatcher:

    def __init__(self):

        with open(
            "resume/master_resume.txt",
            "r",
            encoding="utf-8"
        ) as f:

            self.resume = self.clean_text(
                f.read()
            )

        self.resume_words = self.extract_keywords(
            self.resume
        )

        print("=" * 60)
        print("Resume Keywords Loaded :", len(self.resume_words))
        print("=" * 60)

    def clean_text(self, text):

        if not text:
            return ""

        text = re.sub(
            r"<[^>]+>",
            " ",
            text
        )

        text = re.sub(
            r"&nbsp;",
            " ",
            text
        )

        text = re.sub(
            r"&amp;",
            "&",
            text
        )

        text = re.sub(
            r"[^a-zA-Z0-9 ]",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text.lower()

    def extract_keywords(self, text):

        stop_words = {

            "the","and","for","with","this","that","from","into",
            "your","their","have","will","were","been","being",
            "about","also","using","used","over","under","more",
            "than","our","you","they","his","her","its","who",
            "where","when","what","which","while","during",
            "www","http","https","com","gmail","linkedin",
            "phone","email"

        }

        words = []

        for word in text.split():

            if len(word) < 3:
                continue

            if word in stop_words:
                continue

            words.append(word)

        return set(words)

    def match(self, jobs):

        for job in jobs:

            text = (

                job.get(
                    "title",
                    ""
                )

                +

                " "

                +

                job.get(
                    "description",
                    ""
                )

            )

            text = self.clean_text(text)

            job_words = self.extract_keywords(text)

            matched = sorted(

                self.resume_words.intersection(
                    job_words
                )

            )

            # ---------- SCORE ----------

            if len(matched) == 0:

                score = 0

            else:

                score = int(

                    (

                        len(matched)

                        /

                        max(
                            len(self.resume_words),
                            1
                        )

                    )

                    *

                    300

                )

            score = min(score, 100)

            # ---------- BOOST ----------

            important = [

                "python",
                "excel",
                "sql",
                "power",
                "tableau",
                "analytics",
                "operations",
                "management",
                "stakeholder",
                "business",
                "customer",
                "deployment",
                "crm",
                "fleet",
                "account"

            ]

            for skill in important:

                if skill in text:

                    score += 3

            score = min(score, 100)

            job["resume_score"] = score

            job["matched_keywords"] = ", ".join(
                matched[:30]
            )

            print(
                f"{job.get('title','')} --> ATS {score}%"
            )

        return jobs