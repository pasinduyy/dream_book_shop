import pandas as pd

class DataCleaner:
    REQUIRED_COLUMNS = {
        "book": "",
        "author": "Unknown Author",
        "publication_date": "",
        "language": "Unknown",
        "publisher": "Unknown Publisher",
        "isbn": "",
        "bnb_id": "",
    }

    COLUMN_RENAMES = {
        "publication date": "publication_date",
        "book publisher": "publisher",
        "isbn": "isbn",
        "bnb id": "bnb_id",
    }

    def clean(self, dataframe: pd.DataFrame) -> pd.DataFrame:
        cleaned = dataframe.copy()
        # Standard column names make the analysis classes easier to reuse.
        cleaned.columns = [self._normalise_column_name(column) for column in cleaned.columns]
        cleaned = cleaned.rename(columns=self.COLUMN_RENAMES)

        for column, default_value in self.REQUIRED_COLUMNS.items():
            if column not in cleaned.columns:
                cleaned[column] = default_value

        cleaned["book"] = self._clean_text_column(cleaned["book"], "")
        cleaned["author"] = self._clean_text_column(cleaned["author"], "Unknown Author")
        cleaned["publication_date"] = self._clean_text_column(cleaned["publication_date"], "")
        cleaned["language"] = self._clean_text_column(cleaned["language"], "Unknown")
        cleaned["publisher"] = self._clean_text_column(cleaned["publisher"], "Unknown Publisher")
        cleaned["isbn"] = self._clean_isbn_column(cleaned["isbn"])
        cleaned["bnb_id"] = self._clean_text_column(cleaned["bnb_id"], "")

        # Publication year is needed by the time-based reports.
        cleaned["publication_year"] = cleaned["publication_date"].apply(self._extract_year)
        return cleaned

    def _normalise_column_name(self, column: str) -> str:
        return str(column).strip().lower()

    def _clean_text_column(self, series: pd.Series, default_value: str) -> pd.Series:
        cleaned = series.fillna("").astype(str).str.strip()
        return cleaned.mask(cleaned == "", default_value)

    def _clean_isbn_column(self, series: pd.Series) -> pd.Series:
        cleaned = series.fillna("").astype(str).str.strip()
        missing_markers = {"", "nan", "none", "null", "n/a", "na"}
        return cleaned.mask(cleaned.str.lower().isin(missing_markers), "")

    def _extract_year(self, value: object):
        if pd.isna(value):
            return pd.NA

        text_value = str(value).strip()
        if not text_value:
            return pd.NA

        match = pd.Series([text_value]).str.extract(r"(\d{4})", expand=False).iloc[0]
        if pd.isna(match):
            return pd.NA

        year = int(match)
        if 1000 <= year <= 2100:
            return year
        return pd.NA
