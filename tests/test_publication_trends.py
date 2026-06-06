import pandas as pd

from analysis.publication_trends import PublicationTrendsAnalysis


# Checks that only valid publication years are counted.
def test_publication_trends_returns_correct_year_counts():
    dataframe = pd.DataFrame({"publication_year": [2020, 2020, 2021, pd.NA]})

    result = PublicationTrendsAnalysis().execute(dataframe)

    assert result["data"].to_dict() == {2020: 2, 2021: 1}
    assert result["chart_type"] == "line"
