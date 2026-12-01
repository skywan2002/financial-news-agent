from agent import analyze_news
from pipeline import (
    save_news,
    generate_news_id,
    is_duplicate
)

def main():
    print("Financial News Intelligence Agent")
    print("Paste your financial news below.")
    print("Type END on a new line to finish.\n")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    news_text = "\n".join(lines).strip()

    if not news_text:
        print("No news provided.")
        return

    try:
        news_id = generate_news_id(news_text)

        if is_duplicate(news_id):
            print("Duplicate news detected. Skipping.")
            return

    except (ValueError, OSError) as e:
        print(f"Input or file error: {e}")
        return

    print("\nAnalyzing financial news...")

    analysis = analyze_news(news_text)

    if analysis is None:
        print("News analysis failed.")
        return

    save_news(news_text, analysis)

if __name__ == "__main__":
    main()