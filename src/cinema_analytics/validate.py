import pandas as pd


class DataQualityError(ValueError):
    """Violação de um contrato de dados."""


REQUIRED = {
    "ratings": {"userId", "movieId", "rating", "timestamp"},
    "movies": {"movieId", "title", "genres"},
    "tmdb": {"id", "original_language", "budget", "revenue"},
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise DataQualityError(message)


def positive_ids(series: pd.Series, name: str, unique: bool = False) -> None:
    values = pd.to_numeric(series, errors="coerce")
    require(bool((values.notna() & values.gt(0) & values.mod(1).eq(0)).all()),
            f"{name}: IDs devem ser inteiros positivos e não nulos")
    if unique:
        require(not values.duplicated().any(), f"{name}: IDs duplicados")


def validate(data: dict[str, pd.DataFrame]) -> dict[str, int]:
    for name, columns in REQUIRED.items():
        frame = data[name]
        missing = columns - set(frame.columns)
        require(not missing, f"{name}: colunas ausentes: {sorted(missing)}")
        require(not frame.empty, f"{name}: arquivo vazio")

    ratings, movies, tmdb = (data[name] for name in ("ratings", "movies", "tmdb"))
    positive_ids(ratings["userId"], "ratings.userId")
    positive_ids(ratings["movieId"], "ratings.movieId")
    positive_ids(movies["movieId"], "movies.movieId", unique=True)
    positive_ids(tmdb["id"], "tmdb.id", unique=True)

    score = pd.to_numeric(ratings["rating"], errors="coerce")
    require(bool((score.between(0.5, 5) & score.mul(2).mod(1).eq(0)).all()),
            "ratings.rating: esperado valor de 0,5 a 5 em passos de 0,5")
    require(not ratings.duplicated(["userId", "movieId"]).any(),
            "ratings: avaliações duplicadas para usuário e filme")
    require(bool(ratings["movieId"].isin(movies["movieId"]).all()),
            "ratings.movieId: referências órfãs")
    for frame, col in ((movies, "title"), (tmdb, "original_language")):
        require(bool((frame[col].notna() & frame[col].astype(str).str.strip().ne("")).all()),
                f"{col}: valor ausente ou vazio")
    for column in ("budget", "revenue"):
        values = pd.to_numeric(tmdb[column], errors="coerce")
        require(bool((values.notna() & values.ge(0)).all()),
                f"tmdb.{column}: esperado número não negativo")

    return {name: len(frame) for name, frame in data.items()}
