import json
import pandas as pd


# Applies business transformation rules to the data
class DataTransformer:
    """
    Handles all business transformation rules.
    """

    @staticmethod
    def clean_sku(sku):
        """
        Remove PROD- and SKU- prefixes.
        """
        # Return None if SKU is missing or empty
        if pd.isna(sku) or str(sku).strip() == "":
            return None

        # Remove unwanted SKU prefixes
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
            # Parse the customer JSON data
            customer = json.loads(blob)

            return {
                "customer_id": customer["id"],
                "customer_country": customer["country"]
            }

        except Exception:
            # Return None if JSON is invalid
            return None

    @staticmethod
    def convert_currency(amount, currency, rates_dict):
        """
        Convert source currency to USD.
        """
        # Check if the currency exists in the exchange rates
        if currency not in rates_dict:
            return None

        # Convert the amount to USD and round to 2 decimal places
        return round(float(amount) * float(rates_dict[currency]), 2)