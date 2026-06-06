import pandas as pd

from analysis.base_analysis import AnalysisStrategy


class LanguageDistributionAnalysis(AnalysisStrategy):
    def execute(self, dataframe: pd.DataFrame) -> dict:
        # Percentages help explain the count distribution.
        counts = dataframe["language"].replace("", "Unknown").value_counts()
        total = int(counts.sum())
        percentages = (counts / total * 100).round(2) if total else counts
        summary = f"The dataset contains books in {len(counts)} language groups across {total} records."

        return {
            "title": "Language Distribution of Books",
            "data": counts,
            "percentages": percentages,
            "chart_type": "pie",
            "summary": summary,
            "file_name": "language_distribution.png",
        }
