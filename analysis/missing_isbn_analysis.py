import pandas as pd

from analysis.base_analysis import AnalysisStrategy


class MissingISBNAnalysis(AnalysisStrategy):
    def execute(self, dataframe: pd.DataFrame) -> dict:
        # Blank and null ISBN values are both treated as missing.
        total_records = len(dataframe)
        missing_count = int(dataframe["isbn"].fillna("").astype(str).str.strip().eq("").sum())
        available_count = total_records - missing_count
        missing_percentage = round((missing_count / total_records * 100), 2) if total_records else 0

        data = pd.Series({"Missing ISBN": missing_count, "Available ISBN": available_count})
        summary = f"{missing_count} of {total_records} records have no ISBN ({missing_percentage}%)."

        return {
            "title": "Missing ISBN Analysis",
            "data": data,
            "missing_count": missing_count,
            "missing_percentage": missing_percentage,
            "chart_type": "bar",
            "summary": summary,
            "file_name": "missing_isbn_analysis.png",
        }
