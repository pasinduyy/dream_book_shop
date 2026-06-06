import pandas as pd

from data_cleaner import DataCleaner


# Checks that missing values are replaced safely.
def test_data_cleaning_handles_missing_isbn_and_publisher_safely():
    dataframe = pd.DataFrame(
        {
            "book": ["Book A", "Book B"],
            "author": ["Author A", None],
            "publication date": ["2020", None],
            "language": ["English", ""],
            "book publisher": [None, "Publisher B"],
            "ISBN": [None, " "],
            "BNB id": ["BNB1", "BNB2"],
        }
    )

    cleaned = DataCleaner().clean(dataframe)

    assert cleaned.loc[0, "publisher"] == "Unknown Publisher"
    assert cleaned.loc[0, "isbn"] == ""
    assert cleaned.loc[1, "isbn"] == ""
    assert cleaned.loc[1, "author"] == "Unknown Author"
    assert cleaned.loc[1, "language"] == "Unknown"
