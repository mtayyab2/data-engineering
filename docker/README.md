## 1. Postgres Data Ingestion with Docker

A containerized data pipeline that ingests NYC Yellow Taxi trip records into PostgreSQL using efficient chunk-based processing.

**Architecture:**
- **PostgreSQL 18** - Production-grade relational database for storing trip records
- **pgAdmin** - Web-based administration interface for database management
- **Python ingestion script** - Automated ETL pipeline with memory-efficient streaming

**Key Features:**
- Memory-efficient chunk-based CSV processing
- Automated schema inference from data
- Configurable ingestion parameters
- Docker Compose orchestration for reproducible environments

**Quick Start:**

1. **Configure environment**
```bash
   cd docker
   cp .env.example .env
   # Edit .env with your database credentials
```

2. **Launch services**
```bash
   docker-compose up -d
```
   Access pgAdmin at `http://localhost:8080`

3. **Ingest data**
```bash
   python ingest_data.py --year 2021 --month 1
```

**Configuration Options:**

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--year` | Year of taxi data | Required |
| `--month` | Month of taxi data | Required |
| `--chunk-size` | Rows per batch | 100000 |
| `--target-table` | Destination table | `yellow_taxi_trips` |
| `--pg-user` | PostgreSQL username | `postgres` |
| `--pg-password` | PostgreSQL password | `postgres` |
| `--pg-host` | Database host | `localhost` |
| `--pg-port` | Database port | `5432` |
| `--pg-database` | Database name | `ny_taxi` |

**Example Usage:**
```bash
# Ingest with custom chunk size
python ingest_data.py --year 2021 --month 1 --chunk-size 50000

# Ingest to remote database
python ingest_data.py --year 2021 --month 1 \
  --pg-host db.example.com \
  --pg-user admin \
  --pg-password secret
```

## Requirements

- Docker & Docker Compose
- Python 3.13.11
- Dependencies: `pandas`, `sqlalchemy`, `psycopg2-binary`, `pyarrow`

## Data Source

NYC Taxi & Limousine Commission trip records provided by [DataTalksClub](https://github.com/DataTalksClub/nyc-tlc-data).

## License

MIT

---

*Part of the [DataTalksClub Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp)*