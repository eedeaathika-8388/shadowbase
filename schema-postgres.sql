-- ShadowBase PostgreSQL Schema Initialization Script (Production: Neon / Render)
-- Idempotent so restarts preserve all existing migrations and data.

CREATE TABLE IF NOT EXISTS students (
    id BIGSERIAL PRIMARY KEY,
    student_code VARCHAR(20) NOT NULL UNIQUE,
    full_name VARCHAR(120) NOT NULL,
    department VARCHAR(80) NOT NULL,
    semester INT NOT NULL DEFAULT 1,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS courses (
    id BIGSERIAL PRIMARY KEY,
    course_code VARCHAR(20) NOT NULL UNIQUE,
    course_name VARCHAR(120) NOT NULL,
    department VARCHAR(80) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS enrollments (
    id BIGSERIAL PRIMARY KEY,
    student_id BIGINT NOT NULL,
    course_id BIGINT NOT NULL,
    grade VARCHAR(5),
    enrolled_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_enroll_student FOREIGN KEY (student_id) REFERENCES students(id),
    CONSTRAINT fk_enroll_course FOREIGN KEY (course_id) REFERENCES courses(id)
);

-- ShadowBase Internal Metadata Tables
CREATE TABLE IF NOT EXISTS sb_migration_history (
    id BIGSERIAL PRIMARY KEY,
    migration_key VARCHAR(80) NOT NULL,
    version_number INT NOT NULL,
    previous_version INT NOT NULL,
    description VARCHAR(255) NOT NULL,
    strategy_phase VARCHAR(30) NOT NULL,
    target_table VARCHAR(64) NOT NULL,
    target_column VARCHAR(64),
    operation_type VARCHAR(40) NOT NULL,
    safe_ddl_summary VARCHAR(500) NOT NULL,
    rollback_ddl_summary VARCHAR(500),
    reversible BOOLEAN NOT NULL DEFAULT FALSE,
    status VARCHAR(25) NOT NULL,
    checksum VARCHAR(64) NOT NULL,
    error_message VARCHAR(1000),
    duration_ms BIGINT NOT NULL DEFAULT 0,
    executed_by VARCHAR(60) NOT NULL DEFAULT 'sandbox-user',
    executed_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    rolled_back_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sb_rollback_history (
    id BIGSERIAL PRIMARY KEY,
    migration_id BIGINT NOT NULL,
    migration_key VARCHAR(80) NOT NULL,
    description VARCHAR(255) NOT NULL,
    previous_version INT NOT NULL,
    restored_version INT NOT NULL,
    status VARCHAR(25) NOT NULL,
    error_message VARCHAR(1000),
    duration_ms BIGINT NOT NULL DEFAULT 0,
    executed_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_rollback_migration FOREIGN KEY (migration_id) REFERENCES sb_migration_history(id)
);

CREATE TABLE IF NOT EXISTS sb_schema_snapshots (
    id BIGSERIAL PRIMARY KEY,
    migration_id BIGINT,
    snapshot_type VARCHAR(20) NOT NULL,
    table_name VARCHAR(64) NOT NULL,
    schema_json TEXT NOT NULL,
    captured_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sb_activity_log (
    id BIGSERIAL PRIMARY KEY,
    event_type VARCHAR(40) NOT NULL,
    severity VARCHAR(15) NOT NULL,
    title VARCHAR(140) NOT NULL,
    details VARCHAR(600),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
