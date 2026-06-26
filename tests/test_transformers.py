from src.transformers.data_transformer import DataTransformer


def test_clean_sku():

    assert DataTransformer.clean_sku(
        "PROD-9921"
    ) == "9921"

    assert DataTransformer.clean_sku(
        "SKU-8821"
    ) == "8821"


def test_parse_customer_blob():

    result = DataTransformer.parse_customer_blob(
        '{"id":44,"country":"US"}'
    )

    assert result["customer_id"] == 44
    assert result["customer_country"] == "US"


def test_invalid_json():

    result = DataTransformer.parse_customer_blob(
        "{bad json"
    )

    assert result is None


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

    assert amount == 118.8