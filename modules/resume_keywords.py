class ResumeKeywords:

    def generate(self, job):

        text = (

            job["title"]

            +

            " "

            +

            job.get("description","")

        )

        keywords = [

            "Operations",

            "Stakeholder Management",

            "Program Management",

            "Project Management",

            "Customer Success",

            "Account Management",

            "CRM",

            "Excel",

            "SQL",

            "Cross Functional"

        ]

        return keywords[:10]