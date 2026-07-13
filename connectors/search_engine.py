class SearchEngine:

    def __init__(self):
        self.connectors = []

    def register(self, connector):
        self.connectors.append(connector)

    def search(self):

        jobs = []

        for connector in self.connectors:

            if hasattr(connector, "fetch_jobs"):
                jobs.extend(connector.fetch_jobs())

            elif hasattr(connector, "search_jobs"):
                jobs.extend(connector.search_jobs())

        return jobs