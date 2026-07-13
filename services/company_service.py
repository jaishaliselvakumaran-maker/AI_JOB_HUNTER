class CompanyService:

    def enrich(self, jobs):

        for job in jobs:

            company = job.get("company", "").lower()

            job["company_size"] = "Unknown"
            job["company_type"] = "Private"
            job["website"] = ""
            job["work_mode"] = "On-site"

            location = job.get("location", "").lower()

            if "remote" in location:
                job["work_mode"] = "Remote"

            elif "hybrid" in location:
                job["work_mode"] = "Hybrid"

            domains = {
                "google": "https://careers.google.com",
                "microsoft": "https://careers.microsoft.com",
                "amazon": "https://www.amazon.jobs",
                "meta": "https://www.metacareers.com",
                "apple": "https://jobs.apple.com",
                "uber": "https://www.uber.com/careers",
                "stripe": "https://stripe.com/jobs",
                "openai": "https://openai.com/careers",
                "atlassian": "https://www.atlassian.com/company/careers",
                "canva": "https://www.canva.com/careers"
            }

            if company in domains:
                job["website"] = domains[company]

            big_companies = [
                "google",
                "amazon",
                "microsoft",
                "meta",
                "apple",
                "uber",
                "stripe",
                "openai",
                "atlassian",
                "canva"
            ]

            if company in big_companies:
                job["company_size"] = "10000+"

        return jobs