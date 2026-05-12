# Weather ETL Pipeline

Pipeline ETL para coleta de dados meteorológicos da cidade de Petrolina/PE via OpenWeatherMap, com orquestração via Apache Airflow e armazenamento em PostgreSQL.
Feito baseado esperado no tutorial de [Luíza Vieira (Dados por Todos)](https://www.youtube.com/@vbluuiza).

## Arquitetura

- **Orquestração**: Apache Airflow (Docker)
- **ETL**: extract → transform → load
- **Dados**: JSON bruto → parquet (temp) → PostgreSQL

## Tecnologias

- Apache Airflow
- PostgreSQL
- Python 3.10+
- Docker & Docker Compose

## Pré-requisitos

- Docker Desktop
- Python 3.10+
- Chave da API OpenWeatherMap

## Instalação

1. Clone o repositório
2. Crie o arquivo `config/.env` com base no `.env.example`
3. Suba os containers:

```bash
docker compose up -d
```

4. Acesse o Airflow em http://localhost:8080 (usuário/senha: `airflow`/`airflow`)

## Variáveis de Ambiente

Crie o arquivo `config/.env` com as seguintes variáveis:

```bash
API_KEY=<sua_chave_openweathermap>
DATABASE=<nome_do_banco>
USER=<usuario_postgres>
PASSWORD=<senha_postgres>
```

## Estrutura do Projeto

```
dags/          — DAGs do Airflow
src/           — Módulos ETL
data/          — Dados brutos e temporários
config/        — Configurações e variáveis de ambiente
```
