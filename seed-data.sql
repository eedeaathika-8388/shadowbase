-- Idempotent seed data compatible with both H2 (PostgreSQL mode) and PostgreSQL

INSERT INTO students (student_code, full_name, department, semester)
SELECT 'INF-2026-001', 'Aarav Sharma', 'Computer Science', 6
WHERE NOT EXISTS (SELECT 1 FROM students WHERE student_code = 'INF-2026-001');

INSERT INTO students (student_code, full_name, department, semester)
SELECT 'INF-2026-002', 'Priya Nair', 'Information Technology', 6
WHERE NOT EXISTS (SELECT 1 FROM students WHERE student_code = 'INF-2026-002');

INSERT INTO students (student_code, full_name, department, semester)
SELECT 'INF-2026-003', 'Rohan Verma', 'Computer Science', 4
WHERE NOT EXISTS (SELECT 1 FROM students WHERE student_code = 'INF-2026-003');

INSERT INTO students (student_code, full_name, department, semester)
SELECT 'INF-2026-004', 'Ananya Reddy', 'Data Science', 6
WHERE NOT EXISTS (SELECT 1 FROM students WHERE student_code = 'INF-2026-004');

INSERT INTO students (student_code, full_name, department, semester)
SELECT 'INF-2026-005', 'Vikram Patel', 'Software Engineering', 8
WHERE NOT EXISTS (SELECT 1 FROM students WHERE student_code = 'INF-2026-005');

INSERT INTO students (student_code, full_name, department, semester)
SELECT 'INF-2026-006', 'Sneha Iyer', 'Cyber Security', 4
WHERE NOT EXISTS (SELECT 1 FROM students WHERE student_code = 'INF-2026-006');

INSERT INTO courses (course_code, course_name, department)
SELECT 'CS-301', 'Database Systems & Internals', 'Computer Science'
WHERE NOT EXISTS (SELECT 1 FROM courses WHERE course_code = 'CS-301');

INSERT INTO courses (course_code, course_name, department)
SELECT 'CS-304', 'Distributed Backend Engineering', 'Computer Science'
WHERE NOT EXISTS (SELECT 1 FROM courses WHERE course_code = 'CS-304');

INSERT INTO courses (course_code, course_name, department)
SELECT 'IT-208', 'Cloud Native Java & DevOps', 'Information Technology'
WHERE NOT EXISTS (SELECT 1 FROM courses WHERE course_code = 'IT-208');

INSERT INTO enrollments (student_id, course_id, grade)
SELECT s.id, c.id, 'A'
FROM students s, courses c
WHERE s.student_code = 'INF-2026-001' AND c.course_code = 'CS-301'
  AND NOT EXISTS (SELECT 1 FROM enrollments e WHERE e.student_id = s.id AND e.course_id = c.id);

INSERT INTO enrollments (student_id, course_id, grade)
SELECT s.id, c.id, 'A+'
FROM students s, courses c
WHERE s.student_code = 'INF-2026-002' AND c.course_code = 'IT-208'
  AND NOT EXISTS (SELECT 1 FROM enrollments e WHERE e.student_id = s.id AND e.course_id = c.id);

INSERT INTO enrollments (student_id, course_id, grade)
SELECT s.id, c.id, 'B+'
FROM students s, courses c
WHERE s.student_code = 'INF-2026-003' AND c.course_code = 'CS-304'
  AND NOT EXISTS (SELECT 1 FROM enrollments e WHERE e.student_id = s.id AND e.course_id = c.id);

INSERT INTO enrollments (student_id, course_id, grade)
SELECT s.id, c.id, 'A'
FROM students s, courses c
WHERE s.student_code = 'INF-2026-004' AND c.course_code = 'CS-301'
  AND NOT EXISTS (SELECT 1 FROM enrollments e WHERE e.student_id = s.id AND e.course_id = c.id);

-- Initial baseline migration record (V1) if history table is empty
INSERT INTO sb_migration_history (
    migration_key, version_number, previous_version, description,
    strategy_phase, target_table, target_column, operation_type,
    safe_ddl_summary, rollback_ddl_summary, reversible, status,
    checksum, duration_ms, executed_by
)
SELECT
    'V001_BASELINE_SCHEMA', 1, 0,
    'Baseline sandbox schema initialized (students, courses, enrollments)',
    'EXPAND', 'students', NULL, 'BASELINE',
    'CREATE TABLE IF NOT EXISTS students, courses, enrollments',
    NULL, FALSE, 'SUCCESS',
    'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
    12, 'system-init'
WHERE NOT EXISTS (SELECT 1 FROM sb_migration_history);

INSERT INTO sb_activity_log (event_type, severity, title, details)
SELECT 'SYSTEM_INIT', 'INFO', 'ShadowBase Sandbox Initialized',
       'Baseline schema V1 ready with sample students, courses, and enrollments.'
WHERE NOT EXISTS (SELECT 1 FROM sb_activity_log);
