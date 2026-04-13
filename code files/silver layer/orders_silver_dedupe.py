from pyspark.sql.functions import col, to_date, row_number
from pyspark.sql.window import Window

spark.sql("CREATE SCHEMA IF NOT EXISTS lakeflow_job_tutorial.silver_schema")

orders_cleaned = spark.table("lakeflow_job_tutorial.silver_schema.orders_cleaned")

w = Window.partitionBy("order_id").orderBy(col("order_date").desc())
order_with_rn = orders_cleaned.withColumn("rn", row_number().over(w))



orders_dedupe = order_with_rn.filter(col("rn") == 1).drop("rn")


# COMMAND ----------

orders_dedupe.write.format("delta").mode("overwrite").saveAsTable("lakeflow_job_tutorial.silver_schema.orders_dedupe")
