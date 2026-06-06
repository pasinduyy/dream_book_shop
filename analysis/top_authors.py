import pandas as pd

from analysis.base_analysis import AnalysisStrategy


class TopAuthorsAnalysis(AnalysisStrategy):
    def __init__(self, limit: int = 5):
        self.limit = limit

    def execute(self, dataframe: pd.DataFrame) -> dict:
        # value_counts returns authors in highest-to-lowest order.
        authors = dataframe["author"].replace("", "Unknown Author")
        counts = authors.value_counts().head(self.limit)
        top_author = counts.index[0] if not counts.empty else "No authors"
        summary = f"The most prolific author is {top_author} with {int(counts.iloc[0])} books." if not counts.empty else "No author data was found."

        return {
            "title": "Top 5 Most Prolific Authors",
            "data": counts,
            "chart_type": "bar",
            "summary": summary,
            "file_name": "top_authors.png",
        }
