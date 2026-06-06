import pandas as pd

from data_loader import CSVDataLoader


# Uses a temporary CSV so the loader test stays independent.
def test_data_loading_works_with_valid_csv(tmp_path):
    csv_path = tmp_path / "books.csv"
    csv_path.write_text(
        "book,author,publication date,language,book publisher,ISBN,BNB id\n"
        "Book A,Author A,2022,English,Publisher A,123,BNB1\n",
        encoding="utf-8",
    )

    dataframe = CSVDataLoader(csv_path).load()

    assert isinstance(dataframe, pd.DataFrame)
    assert len(dataframe) == 1
    assert dataframe.loc[0, "publication_year"] == 2022
    assert dataframe.loc[0, "publisher"] == "Publisher A"
