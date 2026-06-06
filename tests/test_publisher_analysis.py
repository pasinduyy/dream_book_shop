import pandas as pd

from analysis.publisher_analysis import PublisherAnalysis


# Checks that blank publishers are grouped as unknown.
def test_publisher_analysis_handles_missing_publishers():
    dataframe = pd.DataFrame({"publisher": ["Publisher A", "", "Publisher A", "Publisher B"]})

    result = PublisherAnalysis().execute(dataframe)

    assert result["all_data"].to_dict() == {
        "Publisher A": 2,
        "Unknown Publisher": 1,
        "Publisher B": 1,
    }
