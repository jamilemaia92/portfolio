import json

import pandas as pd
import pytest

from src.cinema_analytics.extract import FILES
from src.cinema_analytics.pipeline import run
from src.cinema_analytics.transform import language_summary, movie_ratings
from src.cinema_analytics.validate import DataQualityError, validate


@pytest.fixture
def datasets():
    return {
        "ratings": pd.DataFrame({
            "userId": [1, 2, 1], "movieId": [10, 10, 20],
            "rating": [4.0, 5.0, 3.0], "timestamp": [1, 2, 3],
        }),
        "movies": pd.DataFrame({
            "movieId": [10, 20, 30], "title": ["A", "B", "C"], "genres": ["Drama", "Comedy", "Action"],
        }),
        "tmdb": pd.DataFrame({
            "id": [1, 2, 3], "original_language": ["en", "en", "pt"],
            "budget": [0, 1, 2], "revenue": [1, 2, 0],
        }),
    }


def test_validation(datasets):
    assert validate(datasets) == {"ratings": 3, "movies": 3, "tmdb": 3}


@pytest.mark.parametrize("table,column,value", [
    ("ratings", "rating", 6),
    ("ratings", "rating", 2.3),
    ("ratings", "movieId", 999),
    ("movies", "movieId", 20),
    ("tmdb", "id", None),
    ("tmdb", "revenue", -1),
    ("tmdb", "original_language", ""),
])
def test_invalid_data(datasets, table, column, value):
    datasets[table].loc[0, column] = value
    with pytest.raises(DataQualityError):
        validate(datasets)


def test_missing_column(datasets):
    datasets["ratings"] = datasets["ratings"].drop(columns="rating")
    with pytest.raises(DataQualityError, match="colunas ausentes"):
        validate(datasets)


def test_movie_aggregation(datasets):
    result = movie_ratings(datasets["ratings"], datasets["movies"])
    assert result["movieId"].tolist() == [10, 20]
    assert result["rating_count"].tolist() == [2, 1]
    assert result["rating_mean"].tolist() == [4.5, 3.0]


def test_languages(datasets):
    result = language_summary(datasets["tmdb"])
    assert result["movie_count"].tolist() == [2, 1]
    assert result["percentage"].sum() == pytest.approx(100)


def test_end_to_end(datasets, tmp_path):
    raw = tmp_path / "raw"
    raw.mkdir()
    for name, frame in datasets.items():
        frame.to_csv(raw / FILES[name], index=False)
    processed = tmp_path / "processed"
    report = run(raw, processed)
    assert report["status"] == "passed"
    assert report["output_rows"] == {"movie_ratings": 2, "language_summary": 2}
    assert json.loads((processed / "quality_report.json").read_text()) == report
    assert len(pd.read_csv(processed / "movie_ratings.csv")) == 2
    assert len(pd.read_csv(processed / "language_summary.csv")) == 2
