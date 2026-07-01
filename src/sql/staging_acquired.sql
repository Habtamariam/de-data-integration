-- Create a staging table for PostgreSQL sales data in Snowflake

CREATE OR REPLACE TABLE DE_INTEGRATION.RAW.STG_ACQUIRED_SALES AS

-- Load all records from the raw PostgreSQL source
SELECT *
FROM RAW_ACQUIRED_SALES;