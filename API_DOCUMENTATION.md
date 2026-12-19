# ShadowBase — REST API Documentation

All API responses (except `/api/health`) follow a unified JSON envelope:

```json
{
  "success": true,
  "message": "Human-readable status message",
  "data": { ... },
  "timestamp": "2026-12-19T15:00:00Z"
}
```

---

## 1. Health Check
- **`GET /api/health`**
  - Returns HTTP `200 OK` when DB is reachable, `503 SERVICE_UNAVAILABLE` otherwise.
  - Response: `{ "status": "UP", "application": "ShadowBase", "database": "PostgreSQL", "databaseConnected": true, "latencyMs": 4, "schemaVersion": 1 }`

## 2. Dashboard
- **`GET /api/dashboard`**
  - Live migration counts, current schema version, DB metadata/latency, phase & status breakdown, recent migrations, and latest 10 activity events.

## 3. Schema Manager
- **`GET /api/schema/tables?includeSystem=false`**
  - Lists database tables with column metadata and live row counts.
- **`GET /api/schema/tables/{tableName}`**
  - Returns full column definitions for one table.
- **`GET /api/schema/metadata`**
  - Returns allowlisted sandbox tables and permitted SQL data types.
- **`POST /api/schema/preview-add-column`**
  - Body: `{ "tableName": "students", "columnName": "github_url", "dataType": "VARCHAR", "length": 120, "nullable": true, "defaultValue": null }`
  - Returns `safeDdlPreview`, `rollbackDdlPreview`, `zeroDowntimeCompatible`, `beforeColumns`, and `afterColumns`.
- **`POST /api/schema/columns`**
  - Executes safe `ADD COLUMN` migration, saves `BEFORE`/`AFTER` snapshots, and records history.
- **`POST /api/schema/columns/modify`**
  - Body: `{ "tableName": "students", "columnName": "department", "action": "WIDEN_VARCHAR", "newLength": 160 }`
  - Allowed actions: `WIDEN_VARCHAR`, `SET_NULLABLE`, `SET_DEFAULT`, `DROP_DEFAULT`.
- **`GET /api/schema/snapshots/{migrationId}`**
  - Retrieves stored JSON snapshots for a migration.

## 4. Migration Engine
- **`GET /api/migrations/catalog`**
  - Lists pre-approved Expand–Migrate–Contract templates with live `alreadyApplied` status.
- **`GET /api/migrations/history?status=ALL`**
  - Lists migration records (`ALL`, `SUCCESS`, `FAILED`, `ROLLED_BACK`).
- **`GET /api/migrations/{id}`**
  - Returns migration details plus all associated Before/After schema snapshots.
- **`POST /api/migrations/execute`**
  - Executes a safe migration (`ADD_COLUMN`, `BACKFILL_COLUMN`, `WIDEN_COLUMN`, or `SIMULATE_FAILURE`).
  - Blocks duplicate migration keys and existing columns (`409 Conflict`).

## 5. Validation Engine
- **`POST /api/validation/run`**
  - Runs the full consistency & drift detection suite (connectivity, tables, metadata integrity, legacy reads, checksums, drift).
- **`POST /api/validation/column`**
  - Body: `{ "tableName": "students", "columnName": "email", "expectedType": "VARCHAR", "expectedNullable": true }`

## 6. Rollback Manager
- **`GET /api/rollbacks/eligibility`**
  - Lists every migration with boolean `eligible`, reason, and rollback DDL preview.
- **`GET /api/rollbacks/eligibility/{migrationId}`**
  - Checks eligibility for a single migration.
- **`POST /api/rollbacks/{migrationId}/execute`**
  - Safely executes reversible rollback DDL, updates status to `ROLLED_BACK`, and records audit history.
- **`GET /api/rollbacks/history`**
  - Lists all rollback attempts.

## 7. Zero-Downtime Demonstration
- **`GET /api/demo/status`**
  - Current state of the `students.email` demo, row counts, and educational disclaimer.
- **`POST /api/demo/run`**
  - Executes the full 7-step Expand–Migrate–Contract demonstration with real multi-threaded concurrent reads.
- **`POST /api/demo/concurrency-test?workers=6&requestsPerWorker=12`**
  - Runs a standalone concurrent read load test against `students`.
- **`POST /api/demo/reset`**
  - Rolls back the demo `email` migration so the demo can be re-run cleanly.

## 8. Students (Sandbox Data)
- **`GET /api/students`** — Dynamic read including newly added columns under `extraAttributes`.
- **`GET /api/students/legacy`** — Explicit V1 baseline column query proving backward compatibility.

## Error Status Codes
| Code | Meaning |
| :--- | :--- |
| `400 Bad Request` | Bean validation failure or unsafe schema operation blocked by `SqlIdentifierValidator` |
| `404 Not Found` | Table, column, or migration ID not found |
| `409 Conflict` | Duplicate migration key/column or ineligible rollback attempt |
| `500 Internal Server Error` | Unexpected server error with safe JSON message |
