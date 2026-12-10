# Cinema Analytics | Portfólio de Engenharia de Dados

Projeto de análise e engenharia de dados sobre filmes, utilizando dados MovieLens e TMDB. Evolução de uma análise exploratória em Python para um pipeline ETL reproduzível, com validação de qualidade, testes e integração contínua.

## Objetivos

- Integrar avaliações MovieLens ao catálogo de filmes por `movieId`.
- Calcular indicadores de avaliação por filme e distribuição de idiomas no TMDB.
- Validar esquemas, chaves, integridade referencial e regras de domínio.
- Gerar saídas CSV e um relatório JSON de qualidade.

## Arquitetura

```mermaid
flowchart LR
    A[CSV MovieLens e TMDB] --> B[Extração]
    B --> C[Validação]
    C --> D[Transformação]
    D --> E[CSV processados]
    C --> F[Relatório de qualidade]
    A --> G[Notebook EDA]
```

| Diretório | Conteúdo |
| --- | --- |
| data/raw/ | Datasets originais |
| data/processed/ | Resultados gerados localmente |
| notebooks/ | Análise exploratória original adaptada aos novos caminhos |
| src/cinema_analytics/ | Extração, validação, transformação e orquestração |
| pipelines/ | Interface de execução do ETL |
| tests/ | Testes unitários e de integração |
| docs/ | Arquitetura, contratos de dados e roadmap |
| .github/workflows/ | Integração contínua |

## Executar localmente

Requer Python 3.11 ou 3.12.

```bash
git clone https://github.com/jamilemaia92/portfolio.git
cd portfolio
python -m venv .venv
```

Ative o ambiente: Linux/macOS: `source .venv/bin/activate`; Windows PowerShell: ` .\.venv\Scripts\Activate.ps1`.

```bash
python -m pip install -r requirements.txt
python -m pipelines.run_etl
python -m pytest -q
```

O pipeline aceita `--input-dir` e `--output-dir` para trabalhar com outros diretórios. Por padrão lê `data/raw/` e escreve `data/processed/`.

### Resultados

- `movie_ratings.csv`: quantidade e média de avaliações por filme (apenas filmes avaliados).
- `language_summary.csv`: quantidade e percentual de filmes por idioma original.
- `quality_report.json`: contagem de linhas de entrada e saída, horário UTC e status de validação.

### Notebook

```bash
jupyter notebook
```

Abra [a análise exploratória](notebooks/An%C3%A1lise_Explorat%C3%B3ria_de_dados_de_filmes.ipynb). No Colab, clone o repositório para o ambiente de execução e entre na pasta clonada antes de executar o notebook. Os CSVs não são disponibilizados automaticamente ao abrir um notebook pelo GitHub.

## Qualidade e segurança

O pipeline falha em caso de esquema incompatível, IDs nulos/duplicados, avaliações fora da escala ou referências órfãs. Não requer API, login ou credenciais. Segredos e saídas geradas são ignorados pelo Git.

Veja [arquitetura](docs/architecture.md), [contratos de dados](docs/data-contracts.md) e [roadmap](docs/roadmap.md).

## Dados e atribuição

Os arquivos foram preservados do projeto original. Fontes identificadas: [MovieLens](https://grouplens.org/datasets/movielens/) e [TMDB](https://www.themoviedb.org/). A versão exata e as condições de redistribuição dos arquivos originais ainda precisam ser confirmadas; não se presume uma licença sobre os datasets. Não há API TMDB em uso.

## Autoria

Jamile Maia — análise de dados e desenvolvimento.
