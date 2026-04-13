
-- STEP 1: Ensure Bronze Schema Exists
CREATE SCHEMA IF NOT EXISTS lakeflow_job_tutorial.bronze_schema;

-- STEP 2: 
CREATE OR REPLACE TABLE lakeflow_job_tutorial.bronze_schema.customers_bronze AS
SELECT 
  CustomerID,
  CustomerName,
  ContactNumber,
  Email,
  Address,
  DateOfBirth,
  RegistrationDate,
  EffectiveStartDate,
  EffectiveEndDate
FROM lakeflow_job_tutorial.ingest_schema.customers;