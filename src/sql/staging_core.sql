-- Create a staging table for SQL Server sales data in Snowflake

CREATE OR REPLACE TABLE DE_INTEGRATION.RAW.STG_CORE_SALES AS

-- Load all records from the raw SQL Server source
SELECT *
FROM RAW_CORE_SALES;