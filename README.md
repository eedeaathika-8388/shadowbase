# ShadowBase — Zero-Downtime Schema Migration Sandbox

**Company:** Infotact Solutions  
**Internship Role:** Associate L1 Intern (Java Development)  
**Tech Stack:** Java 21 · Spring Boot 3.4 · Spring JDBC · H2 / PostgreSQL · HTML5 / CSS3 / JavaScript · Docker · Render / Neon

ShadowBase is an enterprise-style educational sandbox for safely inspecting database schemas, executing **Expand–Migrate–Contract** migrations, testing concurrent read availability during schema evolution, validating database consistency, and rolling back explicitly reversible changes.

> **Educational Sandbox Notice:** ShadowBase demonstrates backward-compatible schema migration techniques in a controlled sandbox. It does **not** guarantee zero downtime in high-traffic production databases where lock timeouts, connection pooling, replication lag, and blue/green application rollouts are also required.

---

## Key Features

| Module | What It Does |
| :--- | :--- |
| **Dashboard** | Live metrics for total, successful, and failed migrations, active schema version, DB latency, phase distribution, and recent activities. |
| **Zero-Downtime Demo** | Interactive 7-step **Expand–Migrate–Contract** walkthrough adding nullable `email` to `students` while running multi-threaded concurrent reads (`ExecutorService`). |
| **Schema Manager** | Database-agnostic table/column viewer (`DatabaseMetaData`), safe **Add Column**, guarded **Modify Column** (widen VARCHAR, relax NOT NULL, set/drop default), and **Before vs After** schema diff preview. |
| **Migration Engine** | Versioned execution (`V1`, `V2`, ...), pre-approved migration catalog, custom safe migration builder, duplicate prevention, SHA-256 checksums, snapshots, and safe failure simulation. |
| **Validation Engine** | Full consistency suite (connectivity, table existence, legacy read compatibility, checksums, drift detection) plus targeted column validation. |
| **Rollback Manager** | Dependency-aware eligibility matrix, explicit reversible DDL preview, snapshot-backed rollback execution, and rollback history log. |
| **Migration History** | Searchable, filterable audit table with detail modal displaying DDL summaries, checksums, error diagnostics, and Before/After snapshots. |

---

## Architecture Overview

```
shadowbase/
├── src/main/java/com/infotact/shadowbase/
│   ├── config/        # Production PostgreSQL URL parser & CORS config
│   ├── controller/    # 8 REST controllers (Health, Dashboard, Schema, Migration, Validation, Rollback, Demo, Student)
│   ├── dto/           # Typed request/response DTOs with Bean Validation
│   ├── exception/     # Custom domain exceptions & GlobalExceptionHandler
│   ├── model/         # Domain models & status/phase enums
│   ├── repository/    # Spring JDBC repositories (H2 & PostgreSQL compatible)
│   └── service/       # Core business logic & SqlIdentifierValidator safety layer
├── src/main/resources/
│   ├── application*.yml
│   ├── db/            # Idempotent schema-h2.sql, schema-postgres.sql, data.sql
│   └── static/        # Single-deployment responsive enterprise frontend
├── sql/               # Standalone copies of database scripts
├── docs/              # Architecture, API, Deployment, Report, Demo Script, PPTX, Screenshots
├── Dockerfile         # Multi-stage Java 21 production container
└── render.yaml        # Render Blueprint for single-click deployment
```

---

## Security & Safety Guarantees

- **No arbitrary SQL execution:** Users can never submit raw SQL.
- **Strict allowlist validation:** `SqlIdentifierValidator` enforces regex identifiers (`^[a-z][a-z0-9_]{1,40}$`), blocks reserved words, protects primary keys, restricts edits to sandbox tables (`students`, `courses`, `enrollments`), and prevents modifying internal `sb_*` metadata tables.
- **Environment-based secrets:** Zero hardcoded database credentials.
- **Production hardening:** H2 Console is disabled automatically under the `prod` profile.

---

## Quick Start (Local Development — H2)

### Prerequisites
- Java 21+ (or compatible JDK compiling `--release 21`)
- Maven 3.9+

### Run Locally
```bash
mvn clean test
mvn spring-boot:run
```
Open **http://localhost:8080** in your browser.  
H2 Console (dev only): **http://localhost:8080/h2-console** (`jdbc:h2:mem:shadowbasedb;MODE=PostgreSQL;DATABASE_TO_LOWER=TRUE;DEFAULT_NULL_ORDERING=HIGH;DB_CLOSE_DELAY=-1`, user: `sa`, blank password).

### Run Production Build (PostgreSQL)
```bash
mvn -B -DskipTests clean package
SPRING_PROFILES_ACTIVE=prod \
DATABASE_URL="jdbc:postgresql://your-host/shadowbase?sslmode=require" \
DB_USERNAME="your_user" \
DB_PASSWORD="your_password" \
java -jar target/shadowbase.jar
```

---

## Environment Variables

| Variable | Required in Prod | Default | Description |
| :--- | :---: | :--- | :--- |
| `SPRING_PROFILES_ACTIVE` | Yes | `dev` | Set to `prod` for PostgreSQL |
| `PORT` | Auto (Render) | `8080` | HTTP server port |
| `DATABASE_URL` | Yes | H2 in-memory | Supports `jdbc:postgresql://`, `postgresql://`, or `postgres://` |
| `DB_USERNAME` | Optional* | `sa` | Required if not embedded in `DATABASE_URL` |
| `DB_PASSWORD` | Optional* | blank | Required if not embedded in `DATABASE_URL` |
| `APP_CORS_ALLOWED_ORIGINS` | No | `*` | Comma-separated allowed origins |

---

## Documentation Deliverables

- [Architecture Guide](docs/ARCHITECTURE.md)
- [API Documentation](docs/API_DOCUMENTATION.md)
- [Deployment Guide (GitHub + Neon + Render)](docs/DEPLOYMENT_GUIDE.md)
- [Test Cases & Results](docs/TEST_CASES_AND_RESULTS.md)
- [Internship Project Report](docs/PROJECT_REPORT.md)
- [Live Demonstration Script](docs/DEMO_SCRIPT.md)
- [Presentation Slides (`ShadowBase_Presentation.pptx`)](docs/ShadowBase_Presentation.pptx)

---

## Health Check & Deployment

- Health Endpoint: `GET /api/health`
- Ready for **Render** via included `Dockerfile` and `render.yaml`.
- See [docs/DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md) for step-by-step live deployment instructions.
