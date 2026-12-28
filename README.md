# Spark, PostgreSQL, and Jupyter

## Start the services

From this directory, run:

```powershell
docker compose up --build -d
```

- JupyterLab: http://localhost:8888
- Spark application UI (Jobs/DAG): http://localhost:4040/jobs/ while a notebook Spark session is active
- Adminer SQL page: http://localhost:8081
- PostgreSQL: `localhost:5432`

In Adminer, select **PostgreSQL** and use:

- Server: `postgres`
- Username: `spark`
- Password: `spark_local_dev`
- Database: `sparkdb`

These are local-development defaults. Override them by setting `POSTGRES_USER`, `POSTGRES_PASSWORD`, and `POSTGRES_DB` in a `.env` file before starting Compose.

## Run the Spark integration notebook

Open `postgres_spark_integration.ipynb` in JupyterLab and run its cells from top to bottom. It loads `data/tips.csv` into PostgreSQL as `public.tips`, reads that table through Spark JDBC, and demonstrates a `%%sql` query over the Spark DataFrame.

The notebook uses the Compose service name `postgres` for its JDBC connection. From a SQL client on the host, use `localhost` instead.

## Run Alembic migrations in Docker

The `alembic` service is a one-off migration runner; it does not run automatically during startup. Its migrations manage `public.alembic_demo` and `public.bill_tips`; the Spark-managed `public.tips` table is left alone. Alembic autogeneration ignores `tips` while checking other database tables against the models in `app/models/`. Each table has its own model file. `bill_tips` has the same seven columns and PostgreSQL types inferred from `data/tips.csv`.

Build the migration image and apply pending migrations:

```powershell
docker compose run --rm alembic upgrade head
```

Create a new revision after changing or adding a table model under `app/models/`:

```powershell
docker compose run --rm alembic revision --autogenerate -m "describe the schema change"
```

Review the generated migration before applying it with `upgrade head`. Other useful commands include:

```powershell
docker compose run --rm alembic current
docker compose run --rm alembic history
```

The migration container reads the PostgreSQL settings from the project `.env` file and connects to the Compose hostname `postgres`.
