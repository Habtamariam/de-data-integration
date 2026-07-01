from src.transformers.data_transformer import DataTransformer


# Test SKU prefix removal
def test_clean_sku():

    assert DataTransformer.clean_sku(
        "PROD-9921"
    ) == "9921"

    assert DataTransformer.clean_sku(
        "SKU-8821"
    ) == "8821"


# Test customer JSON parsing
def test_parse_customer_blob():

    result = DataTransformer.parse_customer_blob(
        '{"id":44,"country":"US"}'
    )

    assert result["customer_id"] == 44
    assert result["customer_country"] == "US"


# Test handling of invalid JSON
def test_invalid_json():

    result = DataTransformer.parse_customer_blob(
        "{bad json"
    )

    assert result is None


# Test currency conversion to USD
def test_currency_conversion():

    rates = {
        "USD": 1,
        "EUR": 1.08,
        "GBP": 1.27
    }

    amount = DataTransformer.convert_currency(
        110,
        "EUR",
        rates
    )

    # Verify the converted amount
    assert amount == 118.8