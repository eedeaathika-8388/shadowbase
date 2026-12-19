# ShadowBase — Final Live Demonstration Script (5–7 Minutes)

This script is written in simple, confident language for presenting **ShadowBase** during your Infotact Solutions internship evaluation.

---

### 1. Opening & Problem Statement (45 sec)
> "Hello everyone. Today I'm presenting **ShadowBase — a Zero-Downtime Schema Migration Sandbox**, built with **Java 21, Spring Boot, Spring JDBC, and PostgreSQL** for Infotact Solutions.  
> In real software systems, changing a database table while users are online can break running code or lock reads. ShadowBase is an educational sandbox that demonstrates how engineers evolve schemas safely using the **Expand–Migrate–Contract** strategy."

### 2. Dashboard Walkthrough (45 sec)
- Show the **Dashboard** page:
  - Total, Successful, and Failed migration counters.
  - Current Schema Version (`V1`).
  - Live Database Connection Status card (showing engine, version, ping latency, active profile).
  - Expand–Migrate–Contract phase bars and Recent Activity Log.

### 3. Live Zero-Downtime Demonstration (2 min)
- Navigate to **Zero-Downtime Demo**.
- Point out the honest **Educational Sandbox Notice** explaining that this sandbox teaches compatible techniques rather than guaranteeing production zero downtime.
- Show the live `students` table: currently **no `email` column**.
- Click **Run Full Demo** and walk through the 7 stages:
  1. Baseline inspection confirms 6 existing student records.
  2. **EXPAND** adds a nullable `email` column (`VARCHAR(150)`).
  3. **CONCURRENT READ TEST** spawns 6 worker threads issuing 72 real `SELECT` reads simultaneously while the backfill runs → show **100% availability** and latency metrics.
  4. **MIGRATE** backfills email addresses for all existing students.
  5. **VALIDATE** verifies the new column type, nullability, and populated rows.
  6. **CONTRACT** explains readiness before enforcing `NOT NULL` in a future production release.
  7. **HISTORY** records everything automatically.
- Scroll down to show the live `students` table now displaying the **`email` (NEW)** column populated for every student!

### 4. Schema Manager & Safety Guards (1 min)
- Open **Schema Manager** → inspect `students`, `courses`, and `enrollments`.
- Type a new column (e.g., `github_url`, nullable `VARCHAR(100)`) and click **Preview Before/After Diff** to highlight the green added column, safe DDL, and rollback DDL preview.
- Explain that arbitrary raw SQL is **never exposed** — `SqlIdentifierValidator` enforces strict allowlists and blocks internal `sb_*` table edits.

### 5. Migration Engine & Failure Simulation (45 sec)
- Open **Migration Engine** → show the pre-approved catalog (note `EMC_STUDENTS_EMAIL` prevents duplicate execution!).
- Click **Trigger Failure Simulation** → explain how failed migrations are caught, logged with clear diagnostics, and never corrupt the schema.

### 6. Validation Engine (30 sec)
- Open **Validation Engine** → click **Run Full Validation**.
- Point out real PASS checks covering DB connectivity, table existence, legacy read compatibility, checksums, and drift detection.

### 7. Rollback Manager & History Modal (1 min)
- Open **Rollback Manager** → show eligibility rules (only explicitly reversible migrations with no dependent newer changes can roll back).
- Click **Rollback** on the demo/test migration → confirm via modal → show the **Rollback History** entry.
- Open **Migration History** → click **View** on any row to display its **Before vs After Schema Snapshot**, safe DDL summary, and SHA-256 checksum.

### 8. Closing (30 sec)
> "All backend APIs are tested with JUnit 5 and Spring Boot Test, packaged with Docker on Java 21, and deployed live on Render with managed PostgreSQL. Thank you — I'm happy to take questions!"
