from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


class ChartVisualizer:
    def __init__(self, output_dir: str | Path | None = None, show_charts: bool = True):
        # output_dir is kept only so older calls do not break.
        self.show_charts = show_charts

    def create_bar_chart(self, data, title: str, x_label: str, y_label: str, file_name: str) -> None:
        series = self._to_series(data)
        fig, ax = plt.subplots(figsize=(10, 6))
        series.plot(kind="bar", ax=ax, color="#4C78A8")
        ax.set_title(title)
        ax.set_xlabel(x_label)
        ax.set_ylabel(y_label)
        ax.tick_params(axis="x", rotation=45)
        plt.tight_layout()
        self._show(fig)

    def create_pie_chart(self, data, title: str, file_name: str) -> None:
        series = self._to_series(data)
        fig, ax = plt.subplots(figsize=(8, 8))
        series.plot(kind="pie", ax=ax, autopct="%1.1f%%", startangle=90)
        ax.set_title(title)
        ax.set_ylabel("")
        plt.tight_layout()
        self._show(fig)

    def create_line_chart(self, data, title: str, x_label: str, y_label: str, file_name: str) -> None:
        fig, ax = plt.subplots(figsize=(10, 6))
        # DataFrame charts are used when each language needs its own line.
        if isinstance(data, pd.DataFrame):
            data.plot(kind="line", marker="o", ax=ax)
        else:
            self._to_series(data).plot(kind="line", marker="o", ax=ax)
        ax.set_title(title)
        ax.set_xlabel(x_label)
        ax.set_ylabel(y_label)
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        self._show(fig)

    def _show(self, fig) -> None:
        # Charts are displayed live for assignment screenshots.
        if self.show_charts:
            plt.show()
        plt.close(fig)

    def _to_series(self, data) -> pd.Series:
        if isinstance(data, pd.Series):
            return data
        return pd.Series(data)
