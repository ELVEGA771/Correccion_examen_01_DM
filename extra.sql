-- Crear la tabla de hechos particionada
CREATE TABLE gold.fct_usage (
    usage_id         BIGSERIAL,
    user_id         INT           NOT NULL,
    plan_id         INT           NOT NULL,
    date_id         INT           NOT NULL,
    city_id         INT           NOT NULL,
    plan_name       VARCHAR(50),
    full_date       DATE          NOT NULL,
    minutes_used        FLOAT,
    messages_sent       INT,
    mb_consumed         FLOAT,
    overage_minutes     FLOAT,
    overage_messages    INT,
    overage_mb          FLOAT,
    base_revenue_usd    NUMERIC(10,2),
    overage_revenue_usd NUMERIC(10,2),
    total_revenue_usd   NUMERIC(10,2)
) PARTITION BY RANGE (full_date);

-- Partición Enero 2025
CREATE TABLE gold.fct_usage_2025_01
    PARTITION OF gold.fct_usage
    FOR VALUES FROM ('2025-01-01') TO ('2025-02-01');

-- Partición Febrero 2025
CREATE TABLE gold.fct_usage_2025_02
    PARTITION OF gold.fct_usage
    FOR VALUES FROM ('2025-02-01') TO ('2025-03-01');

-- Partición para todo lo demás (catch-all)
CREATE TABLE gold.fct_usage_default
    PARTITION OF gold.fct_usage
    DEFAULT;