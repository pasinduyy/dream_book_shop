import pandas as pd

from analysis import (
    LanguageDistributionAnalysis,
    MissingISBNAnalysis,
    PublicationTrendsAnalysis,
    PublisherAnalysis,
    TopAuthorsAnalysis,
    YearLanguageAnalysis,
)
from visualizer import ChartVisualizer


class CLIMenu:
    def __init__(self, dataframe: pd.DataFrame, visualizer: ChartVisualizer | None = None):
        self.dataframe = dataframe
        self.visualizer = visualizer or ChartVisualizer()
        # Each menu number points to one analysis strategy class.
        self.analyses = {
            "1": PublicationTrendsAnalysis(),
            "2": TopAuthorsAnalysis(),
            "3": LanguageDistributionAnalysis(),
            "4": PublisherAnalysis(),
            "5": MissingISBNAnalysis(),
            "6": YearLanguageAnalysis(),
        }

    def run(self) -> None:
        while True:
            self._display_menu()
            choice = input("Choose an option: ").strip()

            if choice == "0":
                print("Goodbye.")
                break

            analysis = self.analyses.get(choice)
            if analysis is None:
                print("Invalid choice. Please select a number from the menu.")
                continue

            result = analysis.execute(self.dataframe)
            self._display_result(result)
            print("\nOpening chart window. Close it to return to the menu.")
            self._create_chart(result)

    def _display_menu(self) -> None:
        print("\n" + "=" * 42)
        print("Dream Book Shop Data Analysis")
        print("=" * 42)
        print("1. Publication Trends Over Time")
        print("2. Top 5 Most Prolific Authors")
        print("3. Language Distribution of Books")
        print("4. Number of Books Published by Each Publisher")
        print("5. Missing ISBN Analysis")
        print("6. Books Published Per Year Categorised by Language")
        print("0. Exit")

    def _create_chart(self, result: dict) -> None:
        data = result["data"]
        if hasattr(data, "empty") and data.empty:
            return

        chart_type = result.get("chart_type")
        title = result["title"]
        file_name = result.get("file_name", "chart.png")

        if chart_type == "bar":
            self.visualizer.create_bar_chart(data, title, "", "Number of Books", file_name)
        if chart_type == "pie":
            self.visualizer.create_pie_chart(data, title, file_name)
        if chart_type == "line":
            self.visualizer.create_line_chart(data, title, "Publication Year", "Number of Books", file_name)

    def _display_result(self, result: dict) -> None:
        print("\n" + "-" * 60)
        print(result["title"])
        print("-" * 60)
        print(result.get("summary", ""))
        print("\nSummary data")
        print(self._format_table(result["data"]))
        if "percentages" in result:
            print("\nPercentages")
            print(self._format_table(result["percentages"], value_header="Percentage"))

    def _format_table(self, data, value_header: str = "Count") -> str:
        if isinstance(data, pd.DataFrame):
            return self._format_dataframe_table(data)
        if isinstance(data, pd.Series):
            return self._format_series_table(data, value_header)
        return str(data)

    def _format_series_table(self, series: pd.Series, value_header: str) -> str:
        rows = [["Item", value_header]]
        rows.extend([[str(index), str(value)] for index, value in series.items()])
        return self._build_ascii_table(rows)

    def _format_dataframe_table(self, dataframe: pd.DataFrame) -> str:
        table = dataframe.reset_index()
        table.columns = [str(column).replace("_", " ").title() for column in table.columns]
        rows = [list(table.columns)]
        rows.extend([[str(value) for value in row] for row in table.to_numpy()])
        return self._build_ascii_table(rows)

    def _build_ascii_table(self, rows: list[list[str]]) -> str:
        if not rows:
            return "No data available."

        widths = [max(len(row[index]) for row in rows) for index in range(len(rows[0]))]
        separator = "+-" + "-+-".join("-" * width for width in widths) + "-+"
        lines = [separator]

        for row_index, row in enumerate(rows):
            line = "| " + " | ".join(value.ljust(widths[index]) for index, value in enumerate(row)) + " |"
            lines.append(line)
            if row_index == 0:
                lines.append(separator)

        lines.append(separator)
        return "\n".join(lines)
