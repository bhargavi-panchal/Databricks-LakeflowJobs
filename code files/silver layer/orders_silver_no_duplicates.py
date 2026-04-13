# Databricks notebook source
spark.sql("CREATE SCHEMA IF NOT EXISTS lakeflow_job_tutorial.silver_schema")

orders_cleaned = spark.table("lakeflow_job_tutorial.silver_schema.orders_cleaned")

orders_cleaned.write.format("delta").mode("overwrite").saveAsTable("lakeflow_job_tutorial.silver_schema.orders_dedupe")

# COMMAND ----------

