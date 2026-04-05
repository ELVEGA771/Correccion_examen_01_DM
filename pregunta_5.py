from pyspark.sql import functions as F

# Leer la tabla de hechos desde la BD via JDBC
fact_df = spark.read.format("jdbc") \
    .option("url", db_url) \
    .option("dbtable", "gold.fct_usage") \
    .option("user", db_user) \
    .option("password", db_password) \
    .option("driver", jdbc_driver) \
    .load()

# Filtrar solo registros de 2025
fact_2025 = fact_df.filter(F.year(F.col("full_date")) == 2025)

# Calcular ingreso promedio por plan
avg_revenue_by_plan = (
    fact_2025
    .groupBy("plan_name")
    .agg(
        F.avg("total_revenue_usd").alias("avg_revenue_usd"),
        F.sum("total_revenue_usd").alias("total_revenue_usd"),
        F.count("usage_id").alias("num_user_months")
    )
    .orderBy(F.col("avg_revenue_usd").desc())
)

avg_revenue_by_plan.show()