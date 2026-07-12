from modules.resume_customizer import ResumeCustomizer
from modules.pdf_export import PDFExport
from modules.cover_letter import CoverLetter
from modules.linkedin import LinkedInMessage
from modules.interview import InterviewAI


class ApplicationEngine:

    def __init__(self):

        self.resume = ResumeCustomizer()
        self.exporter = PDFExport()
        self.cover = CoverLetter()
        self.linkedin = LinkedInMessage()
        self.interview = InterviewAI()


    def process_job(self, job):

        resume = self.resume.customize(job)

        filename = (
            job["company"]
            + "_"
            + job["title"].replace("/", "-").replace("\\", "-")
        )

        resume_path = self.exporter.save_resume(
            resume,
            filename
        )

        return {

            "resume": str(resume_path),

            "cover_letter": self.cover.generate(job),

            "linkedin_message": self.linkedin.generate(

                job["company"],

                job["title"]

            ),

            "interview_questions": self.interview.generate(job)

        }