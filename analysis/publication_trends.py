import pandas as pd

from analysis.base_analysis import AnalysisStrategy


class PublicationTrendsAnalysis(AnalysisStrategy):
    def execute(self, dataframe: pd.DataFrame) -> dict:
        # Rows without a valid year cannot be shown on the trend chart.
        valid_years = dataframe.dropna(subset=["publication_year"])
        counts = valid_years["publication_year"].astype(int).value_counts().sort_index()

        if counts.empty:
            summary = "No valid publication years were found."
        else:
            busiest_year = int(counts.idxmax())
            summary = (
                f"{int(counts.sum())} books have valid publication years. "
                f"The busiest year was {busiest_year} with {int(counts.max())} books."
            )

        return {
            "title": "Publication Trends Over Time",
            "data": counts,
            "chart_type": "line",
            "summary": summary,
            "file_name": "publication_trends.png",
        }
