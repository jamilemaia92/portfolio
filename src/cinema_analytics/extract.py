from pathlib import Path

import pandas as pd

FILES = {
    "ratings": "ratings.csv",
    "movies": "movies.csv",
    "tmdb": "tmdb_5000_movies.csv",
}


def extract(input_dir: Path) -> dict[str, pd.DataFrame]:
    """Carrega os CSVs originais sem alterar os arquivos."""
    return {name: pd.read_csv(input_dir / filename) for name, filename in FILES.items()}
