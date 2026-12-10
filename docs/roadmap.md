# Roadmap

## Fundação
- Reorganização, README, dependências e documentação.
- ETL local, validação, testes e integração contínua.
- Preservação dos datasets e da análise exploratória.

## Próximas etapas
- Confirmar versão, origem e termos de redistribuição dos datasets.
- Adicionar ambiente com dependências travadas e testes de regressão sobre resultados reais.
- Evoluir para DuckDB ou PostgreSQL e modelagem dimensional.
- Implementar dbt e testes de modelos SQL; manter rastreabilidade entre fontes.
- Adicionar Airflow apenas quando houver necessidade de agendamento e dependências entre tarefas.
- Avaliar Spark apenas com volumes ou requisitos distribuídos reais.
- Criar dashboard e publicar indicadores de negócio.

API, autenticação e gerenciamento de tokens ficam fora do escopo atual. Implementar apenas quando existirem recursos que necessitem de acesso protegido.
