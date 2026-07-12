"""
connectors/search_engine.py

Central search engine for AI Job Hunter.
This engine coordinates all job connectors and returns a single list of jobs.
"""

from typing import List, Dict


class SearchEngine:
    def __init__(self):
        self.connectors = []

    def register(self, connector):
        """
        Register a connector.

        Example:
            engine.register(GreenhouseConnector())
        """
        self.connectors.append(connector)

    def search(self) -> List[Dict]:
        """
        Run every registered connector and combine results.
        """

        all_jobs = []

        for connector in self.connectors:

            try:
                jobs = connector.fetch_jobs()

                if jobs:
                    all_jobs.extend(jobs)

                print(
                    f"[SUCCESS] {connector.__class__.__name__} "
                    f"returned {len(jobs)} jobs."
                )

            except Exception as e:

                print(
                    f"[ERROR] {connector.__class__.__name__}: {e}"
                )

        return all_jobs