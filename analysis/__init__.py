# Re-export analysis classes for cleaner imports in the menu.
from analysis.language_distribution import LanguageDistributionAnalysis
from analysis.missing_isbn_analysis import MissingISBNAnalysis
from analysis.publication_trends import PublicationTrendsAnalysis
from analysis.publisher_analysis import PublisherAnalysis
from analysis.top_authors import TopAuthorsAnalysis
from analysis.year_language_analysis import YearLanguageAnalysis

__all__ = [
    "LanguageDistributionAnalysis",
    "MissingISBNAnalysis",
    "PublicationTrendsAnalysis",
    "PublisherAnalysis",
    "TopAuthorsAnalysis",
    "YearLanguageAnalysis",
]
