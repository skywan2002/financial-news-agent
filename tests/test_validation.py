
from tools import validate_news


# Test data: valid news analysis
valid_news = {
    "category": "Corporate",
    "sentiment": "Positive",
    "assets": ["Nvidia"],
    "risk_level": "Medium",
    "summary": "Nvidia reported stronger-than-expected revenue.",
    "impact_rationale": "Strong revenue may support investor confidence."
}


def test_valid_news():
    is_valid, error = validate_news(valid_news)

    assert is_valid is True
    assert error is None


def test_invalid_category():
    news = valid_news.copy()
    news["category"] = "Technology"

    is_valid, error = validate_news(news)

    assert is_valid is False
    assert error == "Invalid category."


def test_missing_field():
    news = valid_news.copy()
    del news["summary"]

    is_valid, error = validate_news(news)

    assert is_valid is False
    assert error == "Missing required field: summary"


def test_invalid_assets_type():
    news = valid_news.copy()
    news["assets"] = "Nvidia"

    is_valid, error = validate_news(news)

    assert is_valid is False
    assert error == "Assets must be a list."

def test_invalid_sentiment():
    news = valid_news.copy()
    news["sentiment"] = "Very Positive"

    is_valid, error = validate_news(news)

    assert is_valid is False
    assert error == "Invalid sentiment."

import pytest


@pytest.mark.parametrize("missing_field", [
    "category",
    "sentiment",
    "assets",
    "risk_level",
    "summary",
    "impact_rationale"
])
def test_all_missing_fields(missing_field):
    data = {
        "category": "Corporate",
        "sentiment": "Positive",
        "assets": ["Nvidia"],
        "risk_level": "Medium",
        "summary": "Nvidia reported strong earnings.",
        "impact_rationale": "Strong earnings may support stock prices."
    }

    del data[missing_field]

    is_valid, error = validate_news(data)

    assert is_valid is False
    assert error is not None


@pytest.mark.parametrize("invalid_data", [
    None,
    [],
    "invalid JSON",
    123,
    {}
])
def test_invalid_input_format(invalid_data):
    is_valid, error = validate_news(invalid_data)

    assert is_valid is False
    assert error is not None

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


@pytest.mark.parametrize("sentiment", [
    "Positive", "Neutral", "Negative"
])
def test_valid_sentiments(sample_news, sentiment):
    sample_news["sentiment"] = sentiment

    is_valid, error = validate_news(sample_news)

    assert is_valid is True
    assert error is None


@pytest.mark.parametrize("sentiment", [
    "Bullish", "Unknown", "", None
])
def test_invalid_sentiments(sample_news, sentiment):
    sample_news["sentiment"] = sentiment

    is_valid, error = validate_news(sample_news)

    assert is_valid is False
    assert error is not None


@pytest.mark.parametrize("risk_level", [
    "Low", "Medium", "High"
])
def test_valid_risk_levels(sample_news, risk_level):
    sample_news["risk_level"] = risk_level

    is_valid, error = validate_news(sample_news)

    assert is_valid is True
    assert error is None


@pytest.mark.parametrize("risk_level", [
    "Extreme", "Critical", "", None
])
def test_invalid_risk_levels(sample_news, risk_level):
    sample_news["risk_level"] = risk_level

    is_valid, error = validate_news(sample_news)

    assert is_valid is False
    assert error is not None