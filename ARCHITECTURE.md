# ShadowBase — System Architecture Documentation

## 1. Architectural Style
ShadowBase follows a **layered, single-deployment monolithic architecture** powered by Spring Boot 3.4 (Java 21). Both the REST API backend and the responsive HTML/CSS/JS frontend are bundled and served from a single executable JAR/Docker container to minimize deployment complexity, CORS friction, and hosting costs.

```
┌────────────────────────────────────────────────────────────────┐
│                  Web Browser (Desktop / Mobile)                │
│          HTML5 · CSS3 (Light/Dark) · Vanilla JS SPA            │
└───────────────────────────┬────────────────────────────────────┘
                            │ HTTPS / JSON REST (/api/*)
┌───────────────────────────▼────────────────────────────────────┐
│                Controller Layer (8 REST Controllers)           │
│ Health · Dashboard · Schema · Migration · Validation ·         │
│ Rollback · Demo · Student                                      │
├────────────────────────────────────────────────────────────────┤
│                 Service Layer (Business & Safety)              │
│ SqlIdentifierValidator · DatabaseDialectService ·              │
│ DashboardService · SchemaManagerService ·                      │
│ MigrationEngineService · ValidationEngineService ·             │
│ RollbackManagerService · ZeroDowntimeDemoService               │
├────────────────────────────────────────────────────────────────┤
│              Repository Layer (Spring JDBC)                    │
│ SchemaInspectorRepository (DatabaseMetaData) ·                 │
│ MigrationRepository · RollbackRepository ·                     │
│ SchemaSnapshotRepository · ActivityLogRepository ·             │
│ StudentRepository (dynamic + legacy read queries)              │
├────────────────────────────────────────────────────────────────┤
│              Database Layer (Dual-Dialect Support)             │
│ Dev/Test: H2 (PostgreSQL Mode)  |  Prod: Neon PostgreSQL       │
└────────────────────────────────────────────────────────────────┘
```

## 2. Why Spring JDBC Instead of ORM (JPA/Hibernate)?
Schema migration engines inspect and evolve live DDL structures (`ALTER TABLE`, `DatabaseMetaData`, dynamic `ResultSetMetaData`). Spring JDBC gives:
- Direct, deterministic control over parameterized queries and dialect-aware DDL.
- Zero Hibernate entity-mapping breakage when new columns are added at runtime.
- Lower memory footprint and faster startup inside free-tier cloud containers (Render).

## 3. Expand–Migrate–Contract Pattern
1. **EXPAND:** Add backward-compatible schema elements (e.g., nullable `email` column on `students`). Existing application versions keep reading/writing baseline columns without failure.
2. **MIGRATE:** Safely backfill existing rows in controlled updates while concurrent read traffic continues hitting `students`.
3. **VALIDATE:** Verify column existence, expected data type, nullability, row counts, and zero schema drift.
4. **CONTRACT (Readiness):** Confirm 100% population and readiness before any future release enforces `NOT NULL` or retires legacy columns.

## 4. Database Schema Design
- **Sandbox Tables:** `students`, `courses`, `enrollments`
- **Metadata Tables:**
  - `sb_migration_history` — version tracking, phase, status, checksum, DDL summary, error logs, timestamps.
  - `sb_rollback_history` — rollback execution audit trail.
  - `sb_schema_snapshots` — JSON snapshots captured `BEFORE`, `AFTER`, `ROLLBACK_BEFORE`, and `ROLLBACK_AFTER`.
  - `sb_activity_log` — chronological event feed for dashboard visibility.

## 5. Dual-Database Compatibility (H2 ↔ PostgreSQL)
- **URL Normalization (`DatabaseConfig`):** Automatically converts `postgres://` and `postgresql://` URIs (used by Neon/Render) into `jdbc:postgresql://` with `sslmode=require`.
- **Key Generation:** All inserts use `PreparedStatement` with explicit `new String[]{"id"}` for `GeneratedKeyHolder` compatibility on PostgreSQL.
- **Introspection:** Uses standard JDBC `DatabaseMetaData` with automatic `public`/`PUBLIC` schema resolution.
- **DDL Dialect (`DatabaseDialectService`):** Emits exact H2 or PostgreSQL syntax for `ALTER COLUMN` operations.

## 6. Security Architecture
- No raw SQL endpoint exists anywhere in the backend.
- `SqlIdentifierValidator` strictly validates table names, column names, SQL data types, VARCHAR lengths, and literal defaults.
- Internal metadata tables (`sb_*`) and primary key columns (`id`) are immutable.
- All secrets come from environment variables (`DATABASE_URL`, `DB_USERNAME`, `DB_PASSWORD`).
