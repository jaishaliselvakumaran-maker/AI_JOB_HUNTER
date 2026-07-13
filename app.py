from connectors.search_engine import SearchEngine
from connectors.greenhouse import GreenhouseConnector
from connectors.lever import LeverConnector
from connectors.workday import WorkdayConnector

from services.company_service import CompanyService
from services.resume_matcher import ResumeMatcher
from services.search_service import SearchService
from services.job_ranker import JobRanker

from ai.resume_tailor import ResumeTailor

from database.database import Database
from reports.excel import ExcelReport
from services.email_service import EmailService

from modules.application_engine import ApplicationEngine
from modules.tracker import ApplicationTracker

import config
from datetime import datetime, timedelta


def main():

    print("=" * 70)
    print("AI JOB HUNTER")
    print("=" * 70)

    # --------------------------------------------------
    # SEARCH JOBS
    # --------------------------------------------------

    engine = SearchEngine()

    engine.register(GreenhouseConnector())
    engine.register(LeverConnector())
    engine.register(WorkdayConnector())

    print("\nSearching jobs...\n")

    jobs = engine.search()

    # --------------------------------------------------
    # FILTER + RANK
    # --------------------------------------------------

    service = SearchService()

    relevant_jobs = service.filter_jobs(jobs)

    ranker = JobRanker()

    relevant_jobs = ranker.rank_jobs(relevant_jobs)

    company = CompanyService()

    relevant_jobs = company.enrich(relevant_jobs)

    matcher = ResumeMatcher()

    relevant_jobs = matcher.match(relevant_jobs)

    print(f"\nRelevant Jobs : {len(relevant_jobs)}")

    # --------------------------------------------------
    # DATABASE
    # --------------------------------------------------

    db = Database()

    for job in relevant_jobs:

        db.insert_job(

            job["company"],

            job["title"],

            job["location"],

            "0-2 Years",

            job["apply_link"],

            job["source"],

            job.get("score", 0)

        )

    db.close()

    # --------------------------------------------------
    # GENERATE TAILORED RESUMES
    # --------------------------------------------------

    print("\nGenerating Tailored Resumes...\n")

    tailor = ResumeTailor()

    for job in relevant_jobs[:5]:

        try:

            tailor.generate(job)

        except Exception as e:

            print(e)

    # --------------------------------------------------
    # APPLICATION FILES
    # --------------------------------------------------

    application_engine = ApplicationEngine()

    tracker = ApplicationTracker()

    today = datetime.now()

    follow = today + timedelta(days=7)

    print("\nGenerating Resume + Cover Letter...\n")

    for job in relevant_jobs[:20]:

        try:

            application_engine.process_job(job)

            tracker.add_application(

                job["company"],

                job["title"],

                today.strftime("%Y-%m-%d"),

                follow.strftime("%Y-%m-%d"),

                "Generated Automatically"

            )

        except Exception as e:

            print(e)

    tracker.close()

    # --------------------------------------------------
    # EXCEL REPORT
    # --------------------------------------------------

    print("\nGenerating Excel Report...\n")

    report = ExcelReport()

    report.generate(relevant_jobs)

    file_path = config.OUTPUT_DIR / "AI_Job_Report.xlsx"

    # --------------------------------------------------
    # EMAIL REPORT
    # --------------------------------------------------

    print("\nSending Email...\n")

    email = EmailService()

    email.send_report(file_path)

    print("\nAutomation Finished Successfully 🚀")


if __name__ == "__main__":

    main()