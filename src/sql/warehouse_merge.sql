-- Merge staged sales into the warehouse fact table
-- Update existing records and insert new ones

MERGE INTO DE_INTEGRATION.ANALYTICS.SALES_FACT AS target
USING (

    -- Combine records from both staging tables
    SELECT * FROM DE_INTEGRATION.RAW.STG_CORE_SALES

    UNION ALL

    SELECT * FROM DE_INTEGRATION.RAW.STG_ACQUIRED_SALES

) AS source

-- Match records using the warehouse transaction ID
ON target.warehouse_transaction_id = source.warehouse_transaction_id

-- Update existing records
WHEN MATCHED THEN
UPDATE SET
    source_system = source.source_system,
    source_transaction_id = source.source_transaction_id,
    checkout_timestamp = source.checkout_timestamp,
    customer_id = source.customer_id,
    customer_country = source.customer_country,
    sku = source.sku,
    gross_amount_usd = source.gross_amount_usd,
    tax_amount_usd = source.tax_amount_usd,
    is_refunded = source.is_refunded

-- Insert new records
WHEN NOT MATCHED THEN
INSERT (
    source_system,
    source_transaction_id,
    warehouse_transaction_id,
    checkout_timestamp,
    customer_id,
    customer_country,
    sku,
    gross_amount_usd,
    tax_amount_usd,
    is_refunded
)
VALUES (
    source.source_system,
    source.source_transaction_id,
    source.warehouse_transaction_id,
    source.checkout_timestamp,
    source.customer_id,
    source.customer_country,
    source.sku,
    source.gross_amount_usd,
    source.tax_amount_usd,
    source.is_refunded
);