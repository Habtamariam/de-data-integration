import pandas as pd

from src.transformers.data_transformer import DataTransformer


# Transforms data and tracks rejected records
class PipelineTransformer:
    """
    Handles pipeline business transformations and reject records.
    """

    def __init__(self):
        # Store rejected records
        self.rejects = []

    def transform_core(self, core_df):
        """
        Transform SQL Server (core) sales data.
        """

        rows = []

        # Process each core record
        for _, row in core_df.iterrows():

            customer = DataTransformer.parse_customer_blob(
                row["customer_blob"]
            )

            # Reject invalid customer JSON
            if customer is None:
                self.rejects.append({
                    "source_system": "core",
                    "source_transaction_id": row["tx_id"],
                    "reject_reason": "invalid_customer_blob"
                })
                continue

            sku = DataTransformer.clean_sku(
                row["sku_code"]
            )

            # Reject missing SKU
            if sku is None:
                self.rejects.append({
                    "source_system": "core",
                    "source_transaction_id": row["tx_id"],
                    "reject_reason": "missing_sku"
                })
                continue

            # Build the final sales record
            rows.append({
                "source_system": "core",
                "source_transaction_id": row["tx_id"],
                "warehouse_transaction_id": f"core:{row['tx_id']}",
                "checkout_timestamp": row["checkout_timestamp"],
                "customer_id": customer["customer_id"],
                "customer_country": customer["customer_country"],
                "sku": sku,
                "gross_amount_usd": row["gross_amt_usd"],
                "tax_amount_usd": row["tax_amt"],
                "is_refunded": bool(row["is_refunded"])
            })

        return pd.DataFrame(rows)

    def transform_acquired(self, acquired_df, rates_df):
        """
        Transform PostgreSQL (acquired) sales data.
        """

        rows = []

        # Create currency lookup
        rates = dict(
            zip(
                rates_df["currency"],
                rates_df["rate_to_usd"]
            )
        )

        # Track processed transactions
        seen = set()

        for _, row in acquired_df.iterrows():

            tx_id = row["id"]

            # Detect duplicate transactions
            if tx_id in seen:
                self.rejects.append({
                    "source_system": "acquired",
                    "source_transaction_id": tx_id,
                    "reject_reason": "duplicate_source_transaction"
                })
                continue

            seen.add(tx_id)

            currency = row["currency"]

            # Detect unknown currency
            if currency not in rates:
                self.rejects.append({
                    "source_system": "acquired",
                    "source_transaction_id": tx_id,
                    "reject_reason": "unknown_currency"
                })
                continue

            sku = DataTransformer.clean_sku(
                row["product_sku"]
            )

            gross_usd = DataTransformer.convert_currency(
                row["total_price"],
                currency,
                rates
            )

            # Build the final sales record
            rows.append({
                "source_system": "acquired",
                "source_transaction_id": tx_id,
                "warehouse_transaction_id": f"acquired:{tx_id}",
                "checkout_timestamp": row["sale_date"],
                "customer_id": row["customer_id"],
                "customer_country": "",
                "sku": sku,
                "gross_amount_usd": gross_usd,
                "tax_amount_usd": 0,
                "is_refunded": False
            })

        return pd.DataFrame(rows)