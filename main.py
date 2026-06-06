from pathlib import Path

from data_loader import CSVDataLoader
from menu import CLIMenu


def main() -> None:
    dataset_path = Path("data") / "dataset_books.csv"
    # Load the existing assignment dataset before starting the menu.
    loader = CSVDataLoader(dataset_path)
    dataframe = loader.load()
    menu = CLIMenu(dataframe)
    menu.run()


if __name__ == "__main__":
    main()
