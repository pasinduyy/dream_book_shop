import pandas as pd

from analysis.year_language_analysis import YearLanguageAnalysis


# Checks the grouped year and language table.
def test_year_language_analysis_groups_data_correctly():
    dataframe = pd.DataFrame(
        {
            "publication_year": [2020, 2020, 2021, 2021, 2021],
            "language": ["English", "Sinhala", "English", "English", "Sinhala"],
        }
    )

    result = YearLanguageAnalysis(language_limit=2).execute(dataframe)

    assert result["data"].loc[2020, "English"] == 1
    assert result["data"].loc[2020, "Sinhala"] == 1
    assert result["data"].loc[2021, "English"] == 2
    assert result["data"].loc[2021, "Sinhala"] == 1
