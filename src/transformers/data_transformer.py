import json
import pandas as pd


class DataTransformer:
    """
    Handles all business transformation rules.
    """

    @staticmethod
    def clean_sku(sku):
        """
        Remove PROD- and SKU- prefixes.
        """
        if pd.isna(sku) or str(sku).strip() == "":
            return None

        return (
            str(sku)
            .replace("PROD-", "")
            .replace("SKU-", "")
        )

    @staticmethod
    def parse_customer_blob(blob):
        """
        Extract customer_id and country from JSON.
        """
        try:
            customer = json.loads(blob)

            return {
                "customer_id": customer["id"],
                "customer_country": customer["country"]
            }

        except Exception:
            return None

    @staticmethod
    def convert_currency(amount, currency, rates_dict):
        """
        Convert source currency to USD.
        """
        if currency not in rates_dict:
            return None

        return round(float(amount) * float(rates_dict[currency]), 2)