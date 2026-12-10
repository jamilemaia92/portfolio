import pandas as pd


def movie_ratings(ratings: pd.DataFrame, movies: pd.DataFrame) -> pd.DataFrame:
    """Agrega avaliações e associa título e gênero usando a chave MovieLens."""
    clean = ratings.assign(rating=pd.to_numeric(ratings["rating"]))
    summary = clean.groupby("movieId", as_index=False).agg(
        rating_count=("rating", "size"), rating_mean=("rating", "mean")
    )
    result = summary.merge(movies[["movieId", "title", "genres"]],
                           on="movieId", how="left", validate="one_to_one")
    return result[["movieId", "title", "genres", "rating_count", "rating_mean"]].sort_values(
        ["rating_count", "movieId"], ascending=[False, True]
    ).reset_index(drop=True)


def language_summary(tmdb: pd.DataFrame) -> pd.DataFrame:
    counts = tmdb.groupby("original_language", as_index=False).size().rename(
        columns={"size": "movie_count"}
    )
    counts["percentage"] = counts["movie_count"] / counts["movie_count"].sum() * 100
    return counts.sort_values(["movie_count", "original_language"],
                              ascending=[False, True]).reset_index(drop=True)
