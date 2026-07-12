from docx import Document
from profile import PROFILE


class ResumeCustomizer:

    def __init__(self):

        self.profile = PROFILE


    def customize(self, job):

        doc = Document()

        doc.add_heading(
            "Jaishali Selvakumaran",
            0
        )

        doc.add_heading(
            "Professional Summary",
            level=1
        )

        summary = f"""
MBA graduate with 1 year of experience in Key Account Management,
EV deployment, partner management, fleet operations and stakeholder
coordination. Strong experience working with OEMs, NBFCs and cross
functional teams.
"""

        doc.add_paragraph(summary)


        doc.add_heading(
            "Core Skills",
            level=1
        )

        skills = self.profile["skills"][:]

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
        ).lower()


        for word in [

            "operations",

            "program",

            "customer",

            "account",

            "deployment",

            "implementation",

            "stakeholder",

            "project"

        ]:

            if word in text:

                skills.append(word.title())


        skills = list(dict.fromkeys(skills))


        for skill in skills:

            doc.add_paragraph(

                skill,

                style="List Bullet"

            )


        doc.add_heading(

            "Professional Experience",

            level=1

        )


        doc.add_paragraph("""

Key Account Manager

Seven Fincorp

• Managed OEM and dealer relationships.

• Coordinated EV deployment projects.

• Managed partner onboarding.

• Worked with NBFCs and finance teams.

• Stakeholder management.

• Client relationship management.

• Cross functional coordination.

""")


        doc.add_heading(

            "Education",

            level=1

        )

        doc.add_paragraph(

            "MBA - Business Analytics"

        )


        return doc