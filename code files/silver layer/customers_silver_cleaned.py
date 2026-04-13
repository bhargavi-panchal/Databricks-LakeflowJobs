from pyspark.sql.functions import col

spark.sql("CREATE SCHEMA IF NOT EXISTS lakeflow_job_tutorial.silver_schema")

customers_cleaned = (spark.table("lakeflow_job_tutorial.bronze_schema.customers_bronze")
                     .filter(col("EffectiveEndDate").isNull())
                     .select(
                       col("CustomerID").alias("customer_id"),
                       col("CustomerName").alias("customer_name"),
                       col("ContactNumber").alias("contact_number"),
                       col("Email").alias("email"),
                       col("Address").alias("city"),
                       col("DateOfBirth").alias("dob"),
                       col("RegistrationDate").alias("registration_date")
                     ))
customers_cleaned.write.mode("overwrite")\
  .saveAsTable("lakeflow_job_tutorial.silver_schema.customers_cleaned")