from abc import ABC, abstractmethod

import pandas as pd


class AnalysisStrategy(ABC):
    # All analysis classes use the same execute method shape.
    @abstractmethod
    def execute(self, dataframe: pd.DataFrame) -> dict:
        raise NotImplementedError
