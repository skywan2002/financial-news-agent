import pytest
from tools import validate_news, normalize_assets


@pytest.fixture
def sample_news():
    return {
        "category": "Corporate",
        "sentiment": "Positive",
        "assets": ["Nvidia"],
        "risk_level": "Medium",
        "summary": "Nvidia reported strong earnings.",
        "impact_rationale": "Strong earnings may support stock prices."
    }


# Valid assets
@pytest.mark.parametrize("assets", [
    ["BTC"],
    ["ETH"],
    ["Gold"],
    ["S&P 500"],
    ["NASDAQ"],
    ["USD"],
    ["US Treasury"],
    ["Nvidia"],
    ["BTC", "ETH", "Gold"],
    []
])
def test_valid_assets(sample_news, assets):
    sample_news["assets"] = assets

    is_valid, error = validate_news(sample_news)

    assert is_valid is True
    assert error is None


# Invalid assets
@pytest.mark.parametrize("assets", [
    ["Unknown"],
    ["Invalid Asset"],
    [123],
    [None],
    ["BTC", "Unknown"]
])
def test_invalid_assets(sample_news, assets):
    sample_news["assets"] = assets

    is_valid, error = validate_news(sample_news)

    assert is_valid is False
    assert error is not None


# Asset normalization
@pytest.mark.parametrize("raw_assets, expected", [
    (["Nasdaq"], ["NASDAQ"]),
    (["Nasdaq Composite"], ["NASDAQ"]),
    (["NASDAQ"], ["NASDAQ"]),
    (["BTC"], ["BTC"]),
    (["ETH"], ["ETH"]),
    (["Gold"], ["Gold"]),
    (["Nvidia"], ["Nvidia"]),
    ([], [])
])
def test_normalize_assets(raw_assets, expected):
    assert normalize_assets(raw_assets) == expected