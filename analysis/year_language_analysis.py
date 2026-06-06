import pandas as pd

from analysis.base_analysis import AnalysisStrategy


class YearLanguageAnalysis(AnalysisStrategy):
    def __init__(self, language_limit: int = 5):
        self.language_limit = language_limit

    def execute(self, dataframe: pd.DataFrame) -> dict:
        valid_data = dataframe.dropna(subset=["publication_year"]).copy()

        if valid_data.empty:
            grouped = pd.DataFrame()
            summary = "No valid publication years were found for year-by-language analysis."
        else:
            # Only the most common languages are included to keep the chart clear.
            top_languages = valid_data["language"].value_counts().head(self.language_limit).index
            filtered = valid_data[valid_data["language"].isin(top_languages)]
            grouped = (
                filtered.assign(publication_year=filtered["publication_year"].astype(int))
                .groupby(["publication_year", "language"])
                .size()
                .unstack(fill_value=0)
                .sort_index()
            )
            summary = (
                f"Books were grouped by year for the top {len(top_languages)} languages: "
                f"{', '.join(top_languages)}."
            )

        return {
            "title": "Books Published Per Year by Language",
            "data": grouped,
            "chart_type": "line",
            "summary": summary,
            "file_name": "year_language_analysis.png",
        }
