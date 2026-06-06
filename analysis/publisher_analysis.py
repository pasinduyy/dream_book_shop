import pandas as pd

from analysis.base_analysis import AnalysisStrategy


class PublisherAnalysis(AnalysisStrategy):
    def __init__(self, limit: int = 10):
        self.limit = limit

    def execute(self, dataframe: pd.DataFrame) -> dict:
        # The chart uses only the top publishers so labels stay readable.
        publishers = dataframe["publisher"].replace("", "Unknown Publisher")
        all_counts = publishers.value_counts()
        chart_counts = all_counts.head(self.limit)
        summary = (
            f"{len(all_counts)} publishers were found. "
            f"The chart shows the top {min(self.limit, len(all_counts))} publishers."
        )

        return {
            "title": "Number of Books Published by Each Publisher",
            "data": chart_counts,
            "all_data": all_counts,
            "chart_type": "bar",
            "summary": summary,
            "file_name": "publisher_analysis.png",
        }
