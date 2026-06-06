import pandas as pd

from analysis.top_authors import TopAuthorsAnalysis


# Checks that authors are sorted by book count.
def test_top_authors_returns_highest_authors_in_correct_order():
    dataframe = pd.DataFrame(
        {"author": ["Author B", "Author A", "Author A", "Author C", "Author B", "Author B"]}
    )

    result = TopAuthorsAnalysis(limit=2).execute(dataframe)

    assert list(result["data"].index) == ["Author B", "Author A"]
    assert result["data"].to_dict() == {"Author B": 3, "Author A": 2}
