from __future__ import annotations

import uuid
from typing import Any

SCHEMA_VERSION = "1.0.0"


def op_timeseries_aggregate(data):
    values = [float(point.get("value", 0)) for point in data.get("points", [])]
    return {"count": len(values), "min": min(values) if values else None, "max": max(values) if values else None, "mean": sum(values)/len(values) if values else None}
def op_anomaly_drift(data):
    import math
    baseline, current = [float(x) for x in data.get("baseline", [])], [float(x) for x in data.get("current", [])]
    mean = sum(baseline)/len(baseline) if baseline else 0.0
    variance = sum((x-mean)**2 for x in baseline)/len(baseline) if baseline else 0.0
    sigma = math.sqrt(variance)
    threshold = float(data.get("z_threshold", 3))
    anomalies = [i for i, x in enumerate(current) if sigma and abs((x-mean)/sigma) > threshold]
    drift = (sum(current)/len(current) - mean) if current else 0.0
    return {"baseline_mean": mean, "mean_drift": drift, "anomaly_indexes": anomalies}
def op_kpi_report(data):
    rows = []
    for item in data.get("metrics", []):
        actual, target = float(item.get("actual", 0)), float(item.get("target", 0))
        rows.append({**item, "attainment": actual/target if target else None, "met": actual >= target})
    return {"metrics": rows, "met_count": sum(row["met"] for row in rows)}


OPERATIONS = {
    "timeseries-aggregate": op_timeseries_aggregate,
    "anomaly-drift": op_anomaly_drift,
    "kpi-report": op_kpi_report
}


def dispatch(envelope: dict[str, Any]) -> dict[str, Any]:
    module = envelope.get("module")
    if module not in OPERATIONS:
        raise ValueError(f"unknown module: {module}")
    run_id = str(envelope.get("run_id") or uuid.uuid4())
    output = OPERATIONS[module](envelope.get("input") or {})
    return {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "module": module,
        "output": output,
        "lineage": {"run_id": run_id, "module": module},
    }
