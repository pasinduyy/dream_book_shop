import pandas as pd

from analysis.missing_isbn_analysis import MissingISBNAnalysis


# Checks missing ISBN totals and percentage output.
def test_missing_isbn_analysis_calculates_count_and_percentage_correctly():
    dataframe = pd.DataFrame({"isbn": ["123", "", None, "  "]})

    result = MissingISBNAnalysis().execute(dataframe)

    assert result["missing_count"] == 3
    assert result["missing_percentage"] == 75.0
    assert result["data"].to_dict() == {"Missing ISBN": 3, "Available ISBN": 1}
