import pandas as pd

from analysis.language_distribution import LanguageDistributionAnalysis


# Checks both language counts and percentages.
def test_language_distribution_returns_correct_counts():
    dataframe = pd.DataFrame({"language": ["English", "Sinhala", "English", ""]})

    result = LanguageDistributionAnalysis().execute(dataframe)

    assert result["data"].to_dict() == {"English": 2, "Sinhala": 1, "Unknown": 1}
    assert result["percentages"].to_dict()["English"] == 50.0
