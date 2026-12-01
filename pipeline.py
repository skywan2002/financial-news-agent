import pandas as pd
import hashlib
from pathlib import Path
from datetime import datetime, timezone

from tools import validate_news

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

NEWS_FILE = DATA_DIR / "news_analysis.csv"
ASSETS_FILE = DATA_DIR / "news_assets.csv"

NEWS_COLUMNS = [
    "news_id",
    "processed_at",
    "category",
    "sentiment",
    "risk_level",
    "summary",
    "impact_rationale"
]

ASSET_COLUMNS = [
    "news_id",
    "asset"
]

def generate_news_id(news_text):
    """
    Generate a deterministic SHA-256 ID from news text.
    """
    if not isinstance(news_text, str) or not news_text.strip():
        raise ValueError("News text must be a non-empty string.")

    normalized_text = " ".join(news_text.split())

    return hashlib.sha256(
        normalized_text.encode("utf-8")
    ).hexdigest()

def is_duplicate(news_id):
    """
    Check whether a news ID already exists in the CSV.
    """
    if not NEWS_FILE.exists():
        return False

    if NEWS_FILE.stat().st_size == 0:
        return False

    df = pd.read_csv(
        NEWS_FILE,
        usecols=["news_id"],
        dtype={"news_id": str}
    )

    return news_id in df["news_id"].values

def transform_news(news_text, analysis):
    """
    Validate and transform news analysis into two DataFrames.
    """
    is_valid, error = validate_news(analysis)

    if not is_valid:
        raise ValueError(error)

    news_id = generate_news_id(news_text)

    news_record = {
        "news_id": news_id,
        "processed_at": datetime.now(timezone.utc).isoformat(),
        "category": analysis["category"],
        "sentiment": analysis["sentiment"],
        "risk_level": analysis["risk_level"],
        "summary": analysis["summary"],
        "impact_rationale": analysis["impact_rationale"]
    }

    news_df = pd.DataFrame(
        [news_record],
        columns=NEWS_COLUMNS
    )

    asset_records = [
        {"news_id": news_id, "asset": asset}
        for asset in dict.fromkeys(analysis["assets"])
    ]

    assets_df = pd.DataFrame(
        asset_records,
        columns=ASSET_COLUMNS
    )

    return news_df, assets_df

def append_to_csv(df, file_path):
    """
    Append a DataFrame to a CSV file.
    """
    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    write_header = (
        not file_path.exists()
        or file_path.stat().st_size == 0
    )

    df.to_csv(
        file_path,
        mode="a",
        header=write_header,
        index=False,
        encoding="utf-8"
    )

def save_news(news_text, analysis):
    """
    Validate, transform, deduplicate and save news analysis.
    """
    try:
        news_df, assets_df = transform_news(
            news_text, analysis
        )

        news_id = news_df.iloc[0]["news_id"]

        if is_duplicate(news_id):
            print("Duplicate news detected. Skipping.")
            return False

        append_to_csv(news_df, NEWS_FILE)
        append_to_csv(assets_df, ASSETS_FILE)

        print("News analysis saved successfully.")
        print(f"News ID: {news_id}")

        return True

    except (ValueError, KeyError, TypeError) as e:
        print(f"Data validation error: {e}")
        return False

    except OSError as e:
        print(f"File operation error: {e}")
        return False

    except pd.errors.ParserError as e:
        print(f"CSV parsing error: {e}")
        return False
