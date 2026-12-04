import pytest
import pandas as pd
import pipeline


@pytest.fixture
def sample_news():
    return {
        "category": "Corporate",
        "sentiment": "Positive",
        "assets": ["Nvidia", "NASDAQ"],
        "risk_level": "Medium",
        "summary": "Nvidia reported strong earnings.",
        "impact_rationale": "Strong earnings may support stock prices."
    }


@pytest.fixture
def temp_csv(tmp_path, monkeypatch):
    news_file = tmp_path / "news_analysis.csv"
    assets_file = tmp_path / "news_assets.csv"

    monkeypatch.setattr(pipeline, "NEWS_FILE", news_file)
    monkeypatch.setattr(pipeline, "ASSETS_FILE", assets_file)

    return news_file, assets_file


# News ID generation
def test_same_news_id():
    text = "Nvidia reported strong earnings."

    assert pipeline.generate_news_id(text) == pipeline.generate_news_id(text)


def test_different_news_id():
    assert pipeline.generate_news_id("News A") != pipeline.generate_news_id("News B")


def test_whitespace_normalization():
    assert pipeline.generate_news_id("News A") == pipeline.generate_news_id("News   A")


# Data transformation
def test_transform_news(sample_news):
    news_df, assets_df = pipeline.transform_news(
        "Nvidia reported strong earnings.",
        sample_news
    )

    assert len(news_df) == 1
    assert len(assets_df) == 2
    assert news_df.iloc[0]["category"] == "Corporate"
    assert set(assets_df["asset"]) == {"Nvidia", "NASDAQ"}
    assert all(assets_df["news_id"] == news_df.iloc[0]["news_id"])


def test_transform_duplicate_assets(sample_news):
    sample_news["assets"] = ["Nvidia", "Nvidia", "NASDAQ"]

    _, assets_df = pipeline.transform_news("Test news", sample_news)

    assert len(assets_df) == 2


def test_transform_empty_assets(sample_news):
    sample_news["assets"] = []

    news_df, assets_df = pipeline.transform_news("Test news", sample_news)

    assert len(news_df) == 1
    assert assets_df.empty


# CSV storage
def test_save_news(sample_news, temp_csv):
    news_file, assets_file = temp_csv

    result = pipeline.save_news("Test news", sample_news)

    assert result is True
    assert news_file.exists()
    assert assets_file.exists()

    assert len(pd.read_csv(news_file)) == 1
    assert len(pd.read_csv(assets_file)) == 2


def test_duplicate_news(sample_news, temp_csv):
    news_file, assets_file = temp_csv

    first = pipeline.save_news("Test news", sample_news)
    second = pipeline.save_news("Test news", sample_news)

    assert first is True
    assert second is False
    assert len(pd.read_csv(news_file)) == 1
    assert len(pd.read_csv(assets_file)) == 2


def test_append_multiple_news(sample_news, temp_csv):
    news_file, assets_file = temp_csv

    assert pipeline.save_news("News A", sample_news) is True
    assert pipeline.save_news("News B", sample_news) is True

    assert len(pd.read_csv(news_file)) == 2
    assert len(pd.read_csv(assets_file)) == 4


def test_duplicate_detection(sample_news, temp_csv):
    text = "Test news"
    news_id = pipeline.generate_news_id(text)

    assert pipeline.is_duplicate(news_id) == False

    pipeline.save_news(text, sample_news)

    assert pipeline.is_duplicate(news_id) == True

# ==========================================
# Exception Handling
# ==========================================

@pytest.mark.parametrize("invalid_text", [
    "",
    "   ",
    None,
    123,
    []
])
def test_invalid_news_text(invalid_text):
    with pytest.raises(ValueError):
        pipeline.generate_news_id(invalid_text)


def test_transform_invalid_analysis(sample_news):
    sample_news["sentiment"] = "Unknown"

    with pytest.raises(ValueError):
        pipeline.transform_news("Test news", sample_news)


def test_save_invalid_analysis(sample_news, temp_csv):
    news_file, assets_file = temp_csv

    sample_news["risk_level"] = "Extreme"

    result = pipeline.save_news("Test news", sample_news)

    assert result is False
    assert not news_file.exists()
    assert not assets_file.exists()


def test_save_empty_news(sample_news, temp_csv):
    news_file, assets_file = temp_csv

    result = pipeline.save_news("", sample_news)

    assert result is False
    assert not news_file.exists()
    assert not assets_file.exists()


def test_file_write_error(sample_news, temp_csv, monkeypatch):
    def mock_write_error(*args, **kwargs):
        raise OSError("Simulated file write error")

    monkeypatch.setattr(
        pipeline,
        "append_to_csv",
        mock_write_error
    )

    result = pipeline.save_news("Test news", sample_news)

    assert result is False


def test_empty_csv(temp_csv):
    news_file, _ = temp_csv

    news_file.touch()

    news_id = pipeline.generate_news_id("Test news")

    assert pipeline.is_duplicate(news_id) == False