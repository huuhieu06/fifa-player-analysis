import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
IMAGE_DIR = PROJECT_ROOT / "images"
INPUT_FILE = DATA_DIR / "fifa_players_1000.csv"
TOP10_FILE = DATA_DIR / "top10.csv"
CHART_FILE = IMAGE_DIR / "fifa_players.png"


def load_data(path: Path = INPUT_FILE) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"Không tìm thấy dữ liệu: {path}")
    return pd.read_csv(path)


def top_players(df: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    if "Overall" not in df.columns or "Name" not in df.columns:
        raise ValueError("Dữ liệu phải có các cột 'Name' và 'Overall'")
    return df.sort_values("Overall", ascending=False).head(limit)


def vietnamese_players(df: pd.DataFrame) -> pd.DataFrame:
    if "Nationality" not in df.columns:
        raise ValueError("Dữ liệu phải có cột 'Nationality'")
    return df[df["Nationality"].str.casefold() == "vietnam"]


def plot_countries(df: pd.DataFrame) -> None:
    if "Nationality" not in df.columns:
        raise ValueError("Dữ liệu phải có cột 'Nationality'")

    country = df["Nationality"].value_counts().head(10)
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(country.index, country.values)
    ax.set_title("Top 10 quốc gia có nhiều cầu thủ nhất")
    ax.set_xlabel("Quốc gia")
    ax.set_ylabel("Số cầu thủ")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(CHART_FILE, dpi=150)
    plt.show()


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    df = load_data()

    print(df.describe(include="all"))

    top10 = top_players(df)
    print("\nTop 10 cầu thủ:")
    print(top10[["Name", "Overall"]].to_string(index=False))
    top10.to_csv(TOP10_FILE, index=False)

    vn_players = vietnamese_players(df)
    print("\nCầu thủ Việt Nam:")
    print(vn_players.to_string(index=False))

    plot_countries(df)


if __name__ == "__main__":
    main()
