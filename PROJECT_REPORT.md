# Internship Project Report
## ShadowBase — Zero-Downtime Schema Migration Sandbox

| Field | Details |
| :--- | :--- |
| **Company** | Infotact Solutions |
| **Intern Role** | Associate L1 Intern |
| **Domain** | Java Full-Stack Development |
| **Technology Stack** | Java 21, Spring Boot 3.4, Spring JDBC, H2, PostgreSQL, HTML5/CSS3/JS, Docker, Render, Neon |
| **Project Timeline** | 3 Days |

---

## 1. Executive Summary
Modern web applications must evolve their relational database schemas without breaking active user traffic. **ShadowBase** is a full-stack educational sandbox built to demonstrate safe, backward-compatible database migrations using the **Expand–Migrate–Contract** strategy. It provides an enterprise-style console for inspecting tables, executing safe versioned migrations, simulating concurrent read workloads, validating schema integrity, and rolling back explicitly reversible changes.

---

## 2. Problem Statement
Traditional schema changes—such as adding mandatory `NOT NULL` columns, renaming columns immediately, or executing unguarded `ALTER TABLE` scripts—often cause application downtime, failed SQL queries on older application replicas, or irreversible data loss. Junior developers rarely have a safe, visual sandbox to practice safe migration lifecycles before touching production databases.

---

## 3. Objectives
1. Build a clean, layered **Spring Boot + Spring JDBC** backend supporting both **H2** (local/testing) and **PostgreSQL** (production).
2. Implement the **Expand–Migrate–Contract** migration pattern with version tracking, duplicate prevention, checksums, and snapshots.
3. Provide a **Zero-Downtime Demonstration** using the `students` table with multi-threaded concurrent read verification.
4. Enforce strict **input & identifier safety** without exposing unrestricted SQL execution.
5. Deliver a responsive, enterprise-grade web dashboard bundled into a single production deployment.
6. Verify everything with automated **JUnit 5 / Spring Boot Test** suites and prepare production **Docker + Render + Neon** deployment.

---

## 4. Module Description

### A. Dashboard
Aggregates real-time counts from `sb_migration_history`, live schema version, sandbox table count, student row count, active Spring profile, database engine/version, ping latency, Expand–Migrate–Contract phase distribution, and the latest 10 activity events.

### B. Schema Manager
Uses standard JDBC `DatabaseMetaData` for database-agnostic table/column introspection. Users can safely add new columns (with nullable-first guidance), preview **Before vs After** schema diffs with exact DDL and rollback DDL previews, and perform guarded column modifications (`WIDEN_VARCHAR`, `SET_NULLABLE`, `SET_DEFAULT`, `DROP_DEFAULT`).

### C. Migration Engine
Tracks monotonic schema versions (`V1`, `V2`, ...), prevents duplicate migration keys or columns, computes SHA-256 checksums, stores JSON snapshots before/after execution, runs optional post-migration validation, and includes a safe **failure simulation** mode to test error handling without modifying schema structures.

### D. Validation Engine
Runs a full consistency suite checking DB connectivity, required sandbox and metadata tables, legacy read compatibility, migration checksums, failed migration audit counts, and schema drift detection (confirming every applied `ADD_COLUMN` still exists). Supports targeted single-column verification.

### E. Rollback Manager
Evaluates rollback eligibility per migration: only `SUCCESS` migrations marked explicitly reversible, with existing target columns and no newer dependent active migrations on the same column, can be reversed. Rollbacks capture pre/post snapshots, update status to `ROLLED_BACK`, and log full records to `sb_rollback_history`.

### F. Migration History
Searchable, status-filterable audit table with an inspection modal revealing safe DDL summaries, rollback DDL, SHA-256 checksums, execution durations, error messages, and visual Before/After schema diffs.

### G. Zero-Downtime Demonstration
Automates a 7-stage walkthrough on the `students` table:
1. Baseline table inspection
2. **EXPAND** (add nullable `email` column)
3. Concurrent read test (`ExecutorService` multi-threaded `SELECT` queries alongside backfill)
4. **MIGRATE** (backfill student email values)
5. **VALIDATE** (column type, nullability, and row checks)
6. **CONTRACT** readiness summary
7. History audit confirmation + one-click **Reset Demo** rollback

> **Honest Scope Note:** This sandbox teaches compatible schema migration patterns and concurrent read verification. It does not guarantee zero downtime in high-scale production environments, where lock timeouts, replication lag, and blue/green deployments remain necessary.

---

## 5. Architecture & Security
- **Layered Design:** `controller` → `service` → `repository` → `database`, supported by `config`, `dto`, `model`, and `exception`.
- **SQL Safety:** `SqlIdentifierValidator` blocks arbitrary SQL, reserved keywords, system tables (`sb_*`), primary key edits, and unsafe `NOT NULL` additions on populated tables.
- **Secrets Management:** All database credentials are loaded via environment variables (`DATABASE_URL`, `DB_USERNAME`, `DB_PASSWORD`). `DatabaseConfig` automatically parses Neon/Render `postgres://` and `postgresql://` URIs into JDBC format with SSL.
- **Single-Deployment Container:** Multi-stage `Dockerfile` builds the Spring Boot JAR with Maven + JDK 21 and runs on minimal `eclipse-temurin:21-jre-alpine` under a non-root user.

---

## 6. Testing Summary
Automated unit and integration tests (`SqlIdentifierValidatorTest` and `ShadowBaseIntegrationTest`) verify:
- Identifier validation and SQL injection blocking
- Health check & dashboard endpoints
- Schema preview, add column, and system-table guards
- 7-step Zero-Downtime Demo with 100% concurrent read availability
- Duplicate migration blocking (`409 Conflict`)
- Guarded failure simulation logging
- Full consistency & column validation
- Reversible rollback execution, double-rollback blocking, and rollback history
- Migration history & snapshot retrieval

*(See `docs/TEST_CASES_AND_RESULTS.md` for full execution output.)*

---

## 7. Future Enhancements
- Role-based authentication (RBAC) for admin vs viewer sandbox roles.
- Scheduled automated drift checks and webhook alerts (Slack/Discord).
- Multi-database target workspace switching (PostgreSQL, MySQL, Oracle).
- Exportable PDF/CSV audit compliance reports.

---

## 8. Conclusion
ShadowBase fulfills all internship project requirements within the 3-day timeline, demonstrating solid Java 21 backend architecture, dual-database JDBC engineering, secure schema validation, real multi-threaded testing, an enterprise-quality responsive UI, and production-ready container deployment.
