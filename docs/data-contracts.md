# Contratos de dados

| Fonte | Chave | Campos necessários | Regras |
| --- | --- | --- | --- |
| ratings.csv | userId + movieId | userId, movieId, rating, timestamp | IDs positivos; avaliação 0,5 a 5 em passos de 0,5; par único; filme existente |
| movies.csv | movieId | movieId, title, genres | ID único, positivo; título não vazio |
| tmdb_5000_movies.csv | id | id, original_language, budget, revenue | ID único e positivo; idioma não vazio; valores financeiros não negativos |

Zero em budget/revenue é preservado, sem imputação. O significado de zeros como ausência de informação depende do dataset. A presença de timestamp e genres é verificada, mas sua semântica ainda não é validada. As chaves TMDB e MovieLens pertencem a domínios diferentes e não são cruzadas.

## Saídas

movie_ratings.csv: movieId, title, genres, rating_count, rating_mean. Apenas filmes avaliados; média aritmética sem arredondamento intencional.

language_summary.csv: original_language, movie_count, percentage. Percentual sobre todas as linhas TMDB validadas.

quality_report.json: status, generated_at_utc, input_rows, output_rows.
