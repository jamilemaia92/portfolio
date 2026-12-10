# Arquitetura

## Responsabilidades

- Extração: leitura de snapshots CSV versionados, sem acessar redes.
- Validação: contratos de entrada, com falha explícita antes das transformações.
- Transformação: funções independentes que recebem e retornam DataFrames.
- Orquestração: execução sequencial, logs e gravação das saídas.
- Interface: CLI executável por módulo, sem credenciais.
- Exploração: notebook separado, preservando o trabalho analítico original.

## Decisões técnicas

Pandas foi escolhido pelo pequeno volume atual, simplicidade e compatibilidade com o notebook. Não há necessidade imediata de um cluster, banco remoto, API ou autenticação. A execução integral sobrescreve os mesmos artefatos; os CSVs de origem não são modificados. Cada arquivo de saída é substituído atomicamente, mas o conjunto não constitui uma transação; execuções concorrentes no mesmo diretório não são suportadas.

O relatório descreve somente uma execução bem-sucedida. Em caso de falha, consulte os logs e o código de saída; resultados de uma execução anterior podem permanecer no diretório.

## Observabilidade

Logs com data, nível, fase, volume de registros e erros. O CLI termina com código 1 em erros de validação ou leitura. CI executa testes e o pipeline real.
