# flow-observability

        Time-series aggregation, anomaly and drift detection, and KPI reporting.

        Modules:

        - `timeseries-aggregate`
- `anomaly-drift`
- `kpi-report`

        Every module accepts `{"module": "...", "input": {...}, "run_id": "optional"}`
        through `POST /v1/run`; `GET /healthz` reports readiness. `GET /v1/modules` and
        `GET /v1/modules/{id}` expose versioned input/output JSON Schemas and their canonical
        SHA-256 hash. The runtime is deterministic and has no network, MongoDB, lineage service, or
        model dependency. `coverage.json` contains only capability IDs and an immutable corpus
        snapshot ID—never private job-posting text or MongoDB identifiers.

        ```bash
        uv sync --extra dev
        uv run pytest
        uv run ruff check .
        docker compose up --build
        ```
