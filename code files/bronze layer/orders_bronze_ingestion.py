orders_csv_path = "/Volumes/lakeflow_job_tutorial/ingest_schema/order_files"

orders_df = (spark.read
             .format("csv")
             .option("header",True)
             .option("inferSchema", True)
             .load(orders_csv_path))
spark.sql("CREATE SCHEMA IF NOT EXISTS lakeflow_job_tutorial.bronze_schema")

orders_df.write.format("delta")\
    .mode("overwrite")\
    .saveAsTable("lakeflow_job_tutorial.bronze_schema.orders_bronze")