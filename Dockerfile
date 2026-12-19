# ==========================================
# ShadowBase Production Dockerfile (Java 21)
# Multi-stage build for small, secure image
# ==========================================

# Stage 1: Build JAR using Maven + JDK 21
FROM maven:3.9.9-eclipse-temurin-21 AS builder
WORKDIR /app

# Cache dependencies first
COPY pom.xml .
RUN mvn -B -q dependency:go-offline

# Copy source and build production artifact
COPY src ./src
RUN mvn -B -DskipTests clean package

# Stage 2: Minimal JRE 21 runtime
FROM eclipse-temurin:21-jre-alpine
WORKDIR /app

# Create non-root user for security
RUN addgroup -S shadowbase && adduser -S shadowbase -G shadowbase

COPY --from=builder /app/target/shadowbase.jar app.jar
RUN chown -R shadowbase:shadowbase /app

USER shadowbase

# Render injects PORT dynamically (default 8080)
ENV PORT=8080
ENV SPRING_PROFILES_ACTIVE=prod
ENV JAVA_OPTS="-XX:+UseContainerSupport -XX:MaxRAMPercentage=75.0"

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=5s --start-period=45s --retries=3 \
  CMD wget -qO- "http://127.0.0.1:${PORT}/api/health" || exit 1

ENTRYPOINT ["sh", "-c", "java $JAVA_OPTS -Dserver.port=${PORT} -jar /app/app.jar"]
