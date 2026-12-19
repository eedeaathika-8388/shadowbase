# ShadowBase — Test Cases & Verified Results

**Executed Command:** `mvn -B test`  
**Result:** **BUILD SUCCESS — 15 Tests Run, 0 Failures, 0 Errors, 0 Skipped**  
**Compiler Target:** Java 21 (`javac --release 21`)  
**Framework:** JUnit 5 + Spring Boot Test 3.4.5 + MockMvc + H2 (PostgreSQL Mode)

---

## 1. Unit Tests — `SqlIdentifierValidatorTest` (5/5 Passed)

| ID | Test Case | Expected Behavior | Status |
| :--- | :--- | :--- | :---: |
| UT-01 | `acceptsAllowedTables` | Accepts `students`, `COURSES`, and trimmed `enrollments` | PASS |
| UT-02 | `rejectsUnsafeTables` | Blocks `sb_migration_history`, `pg_shadow`, and SQL injection string `students; DROP TABLE students;--` | PASS |
| UT-03 | `rejectsInvalidColumnNames` | Rejects SQL keyword `select`, leading-digit names, and hyphenated identifiers; accepts `email_address` | PASS |
| UT-04 | `resolvesSafeSqlTypes` | Maps `varchar(150)` → `VARCHAR(150)`, `DECIMAL` → `DECIMAL(10,2)`; rejects invalid lengths and unknown types | PASS |
| UT-05 | `blocksUnsafeLiterals` | Allows safe alphanumeric/`@` literals; rejects `abc'; DROP TABLE students;--` | PASS |

---

## 2. Integration Tests — `ShadowBaseIntegrationTest` (10/10 Passed)

| ID | Test Case | Endpoint(s) Verified | Expected Result | Status |
| :--- | :--- | :--- | :--- | :---: |
| IT-01 | `healthCheckPasses` | `GET /api/health` | HTTP `200`, `status=UP`, `databaseConnected=true`, `schemaVersion >= 1` | PASS |
| IT-02 | `dashboardReturnsStats` | `GET /api/dashboard` | HTTP `200`, 3 sandbox tables, 6 student baseline records | PASS |
| IT-03 | `schemaManagerInspectionAndGuards` | `GET /api/schema/tables`, `POST /api/schema/columns` | Lists 3 tables; blocks `sb_migration_history` alteration with `400` | PASS |
| IT-04 | `schemaPreviewAndAddColumn` | `POST /api/schema/preview-add-column`, `POST /api/schema/columns` | Preview reports zero-downtime compatible DDL; adds `github_handle` (`SUCCESS`) | PASS |
| IT-05 | `zeroDowntimeDemoSucceeds` | `POST /api/demo/run`, `GET /api/students` | All 7 EMC stages execute; **0 failed concurrent reads (100% availability)**; `email` populated | PASS |
| IT-06 | `blocksDuplicateMigration` | `POST /api/migrations/execute` | Duplicate key `DEMO_EMC_STUDENTS_EMAIL` blocked with `409 Conflict` | PASS |
| IT-07 | `simulatedFailureRecordedSafely` | `POST /api/migrations/execute` | Guarded failure logged as `FAILED` with safe diagnostic message; no schema impact | PASS |
| IT-08 | `validationEnginePasses` | `POST /api/validation/run`, `POST /api/validation/column` | `overallPassed=true`, `failedCount=0`, column `email` verified as nullable `VARCHAR` | PASS |
| IT-09 | `rollbackReversesAndTracksHistory` | `GET /api/rollbacks/eligibility`, `POST /api/rollbacks/{id}/execute`, `POST /api/demo/reset`, `GET /api/rollbacks/history` | Reverses eligible columns, blocks double rollback (`409`), resets demo cleanly, records rollback history | PASS |
| IT-10 | `historyAndSnapshotsAccessible` | `GET /api/migrations/history`, `GET /api/migrations/{id}` | Lists full history, confirms `ROLLED_BACK` status, returns ≥ 2 schema snapshots | PASS |

---

## 3. Summary Output
```
[INFO] Running com.infotact.shadowbase.ShadowBaseIntegrationTest
[INFO] Tests run: 10, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 7.770 s
[INFO] Running com.infotact.shadowbase.SqlIdentifierValidatorTest
[INFO] Tests run: 5, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.025 s
[INFO]
[INFO] Results:
[INFO] Tests run: 15, Failures: 0, Errors: 0, Skipped: 0
[INFO] BUILD SUCCESS
```
