# Medallion_Demo - Databricks Lakehouse Pipeline

A production-ready data pipeline implementing the Medallion Architecture pattern for processing customer and order data in Databricks.

## Overview

This job demonstrates a complete ETL workflow using the **Medallion Architecture** (Bronze-Silver-Gold) to transform raw data into analytics-ready datasets. The pipeline processes customer and order data through multiple layers of refinement, with built-in data quality checks and conditional processing logic.

## Architecture

The pipeline follows the three-layer Medallion Architecture pattern:

* **Bronze Layer**: Raw data ingestion from source systems with minimal transformation
* **Silver Layer**: Cleaned, validated, and enriched data ready for business logic
* **Gold Layer**: Aggregated, business-level datasets optimized for analytics and reporting

```
┌─────────────────────────────────────────────────────────────────┐
│                        BRONZE LAYER                             │
│  ┌──────────────────────┐    ┌──────────────────────┐         │
│  │ customers_bronze     │    │ orders_bronze        │         │
│  │   (SQL ingestion)    │    │   (Python ingestion) │         │
│  └──────────┬───────────┘    └──────────┬───────────┘         │
└─────────────┼──────────────────────────┼─────────────────────┘
              │                            │
┌─────────────┼──────────────────────────┼─────────────────────┐
│             │      SILVER LAYER          │                     │
│  ┌──────────▼───────────┐    ┌──────────▼───────────┐         │
│  │ customers_silver     │    │ orders_silver        │         │
│  │   cleaned            │    │   cleaned            │         │
│  └──────────┬───────────┘    └──────────┬───────────┘         │
│             │                            │                     │
│  ┌──────────▼───────────┐    ┌──────────▼───────────┐         │
│  │ customers_silver     │    │ Duplicate Check      │         │
│  │   enriched           │    │   (Condition)        │         │
│  └──────────┬───────────┘    └──────────┬───────────┘         │
│             │                      ┌─────┴─────┐               │
│             │              ┌───────▼─────┐ ┌───▼──────────┐    │
│             │              │ if_duplicates│ │if_no_duplicates│  │
│             │              │   (dedupe)   │ │              │    │
│             │              └───────┬──────┘ └───┬──────────┘    │
└─────────────┼──────────────────────┴────────────┴─────────────┘
              │                      │              │
┌─────────────┼──────────────────────┴──────────────┴─────────────┐
│             │              GOLD LAYER                            │
│             └──────────────────┬───────────────────┘             │
│                     ┌──────────▼───────────┐                     │
│                     │ city_wise_sales_gold │                     │
│                     └──────────┬───────────┘                     │
│                     ┌──────────▼───────────┐                     │
│                     │ gold_layer_statewise │                     │
│                     │  (For-Each Pattern)  │                     │
│                     │  - Maharashtra       │                     │
│                     │  - Gujarat           │                     │
│                     │  - Uttar Pradesh     │                     │
│                     └──────────────────────┘                     │
└──────────────────────────────────────────────────────────────────┘
```

## Workflow Structure

### Bronze Layer - Data Ingestion

Two independent ingestion tasks run in parallel:

#### `customers_bronze_ingestion`
* **Purpose**: Ingest raw customer data from source system

#### `orders_bronze_ingestion`
* **Purpose**: Ingest raw order data from source system

---

### Silver Layer - Data Cleaning & Enrichment

#### Customer Pipeline

1. **`customers_silver_cleaned`**
   * **Purpose**: Clean and validate customer data (null handling, data type validation, etc.)

2. **`customers_silver_enriched`**
   * **Purpose**: Enrich customer data with derived attributes and business logic

#### Orders Pipeline (with Conditional Processing)

1. **`orders_silver_cleaned`**
   * **Purpose**: Clean order data and detect duplicates
   * **Output**: Task value `has_duplicates` (True/False)


2. **`orders_duplicate`** (Condition Task)

   * **Logic**: `{{tasks.orders_silver_cleaned.values.has_duplicates}} == True`
   * **Purpose**: Branch workflow based on duplicate detection


3. **Conditional Branches:**

   * **`if_duplicates`**
     * **Purpose**: Remove duplicate records using deduplication logic
     * **Dependencies**: `orders_duplicate` (runs only if condition is TRUE)

   * **`if_no_duplicates`**

     * **Purpose**: Process clean data without deduplication overhead
     * **Dependencies**: `orders_duplicate` (runs only if condition is FALSE)

---

### Gold Layer - Business Aggregations

1. **`city_wise_sales_gold`**
  * **Purpose**: Create city-level sales aggregations by joining enriched customer and order data

2. **`gold_layer_statewise`** (For-Each Task)
   * **Type**: For-each task
   * **Input Array**: `["Maharashtra", "Gujarat", "Uttar Pradesh"]`
   * **Purpose**: Process sales data for each state in parallel




---

## Key Features

### ✅ Parallel Processing
* Independent data sources (customers and orders) ingest in parallel
* State-wise processing in Gold layer uses For-Each pattern for concurrent execution

### ✅ Data Quality Handling
* Automated duplicate detection in Silver layer
* Conditional branching ensures appropriate processing path
* Task values enable dynamic workflow control

### ✅ Scalable Patterns
* For-Each task pattern enables easy addition of new states
* Modular task structure supports independent development and testing

### ✅ Performance Optimized
* Serverless compute auto-scales based on workload
* Performance target set to `PERFORMANCE_OPTIMIZED`
* SQL Warehouse integration for SQL-based tasks

