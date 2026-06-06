from pathlib import Path

import pandas as pd

from book_factory import BookFactory
from data_cleaner import DataCleaner


class CSVDataLoader:
    def __init__(self, file_path: str | Path, cleaner: DataCleaner | None = None):
        self.file_path = Path(file_path)
        self.cleaner = cleaner or DataCleaner()

    def load(self) -> pd.DataFrame:
        dataframe = pd.read_csv(self.file_path)
        # The loader always returns data that is ready for analysis.
        return self.cleaner.clean(dataframe)

    def load_books(self):
        dataframe = self.load()
        return [BookFactory.from_row(row) for row in dataframe.to_dict(orient="records")]
