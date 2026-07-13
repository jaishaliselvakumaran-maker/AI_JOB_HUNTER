"""
modules/application_engine.py

Application Generator Engine
"""

from ai.resume_tailor import ResumeTailor
from modules.cover_letter import CoverLetterGenerator


class ApplicationEngine:

    def __init__(self):

        self.resume = ResumeTailor()

        self.cover = CoverLetterGenerator()

    def process_job(self, job):

        resume_file = self.resume.generate(job)

        cover_file = self.cover.generate(job)

        return {

            "resume": resume_file,

            "cover_letter": cover_file

        }