from connectors.search_engine import SearchEngine
from connectors.greenhouse import GreenhouseConnector
from connectors.lever import LeverConnector

from services.search_service import SearchService
from services.job_ranker import JobRanker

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
    # Search
    # --------------------------------------------------

    engine = SearchEngine()

    engine.register(GreenhouseConnector())
    engine.register(LeverConnector())

    print("\nSearching jobs...\n")

    jobs = engine.search()

    # --------------------------------------------------
    # Filter
    # --------------------------------------------------

    service = SearchService()

    relevant_jobs = service.filter_jobs(jobs)

    ranker = JobRanker()

    relevant_jobs = ranker.rank_jobs(relevant_jobs)

    print(f"Relevant Jobs : {len(relevant_jobs)}")

    # --------------------------------------------------
    # Database
    # --------------------------------------------------

    db = Database()

    for job in relevant_jobs:

        db.insert_job(

            job["company"],

            job["title"],

            job["location"],

            "0-2 Years",

            job["apply_link"],

            job["source"]

        )

    db.close()

    # --------------------------------------------------
    # Resume + Cover Letter
    # --------------------------------------------------

    application_engine = ApplicationEngine()

    tracker = ApplicationTracker()

    today = datetime.now()

    follow = today + timedelta(days=7)

    print("\nGenerating application files...\n")

    for job in relevant_jobs[:20]:

        try:

            result = application_engine.process_job(job)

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
    # Excel
    # --------------------------------------------------

    print("\nGenerating Excel...\n")

    report = ExcelReport()

    report.generate(relevant_jobs)

    file_path = config.OUTPUT_DIR / "AI_Job_Report.xlsx"

    # --------------------------------------------------
    # Email
    # --------------------------------------------------

    print("\nSending Email...\n")

    email = EmailService()

    email.send_report(file_path)

    print("\nAutomation Finished Successfully 🚀")


if __name__ == "__main__":

    main()