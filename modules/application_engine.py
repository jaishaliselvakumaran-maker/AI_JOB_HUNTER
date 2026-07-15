"""
modules/application_engine.py

AI Application Generator Engine
"""

from ai.resume_tailor import ResumeTailor
from modules.cover_letter import CoverLetterGenerator
from ai.interview_preparation import InterviewPreparation


class ApplicationEngine:

    def __init__(self):

        self.resume = ResumeTailor()

        self.cover = CoverLetterGenerator()

        self.interview = InterviewPreparation()

    def process_job(self, job):

        result = {

            "resume": None,

            "cover_letter": None,

            "interview_guide": None

        }

        # ----------------------------------------
        # AI Resume
        # ----------------------------------------

        try:

            result["resume"] = self.resume.generate(

                job

            )

        except Exception as e:

            print(

                f"[Resume Error] {job.get('company','Unknown')} : {e}"

            )

        # ----------------------------------------
        # AI Cover Letter
        # ----------------------------------------

        try:

            result["cover_letter"] = self.cover.generate(

                job

            )

        except Exception as e:

            print(

                f"[Cover Letter Error] {job.get('company','Unknown')} : {e}"

            )

        # ----------------------------------------
        # AI Interview Preparation
        # ----------------------------------------

        try:

            result["interview_guide"] = self.interview.generate(

                job

            )

        except Exception as e:

            print(

                f"[Interview Guide Error] {job.get('company','Unknown')} : {e}"

            )

        return result