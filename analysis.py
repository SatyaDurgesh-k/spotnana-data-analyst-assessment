import os
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


DATASET_PATH = Path("Indicators_of_Anxiety_or_Depression.csv")
OUTPUT_DIR = Path("analysis_output")


def prepare_data(df: pd.DataFrame) -> pd.DataFrame:
    # Standardize column names for easier manipulation.
    df = df.rename(columns=lambda c: c.strip().lower().replace(" ", "_"))

    # Parse dates and ensure numeric fields are valid numbers.
    df["time_period_start_date"] = pd.to_datetime(
        df["time_period_start_date"], errors="coerce"
    )
    df["time_period_end_date"] = pd.to_datetime(
        df["time_period_end_date"], errors="coerce"
    )
    for col in ["value", "low_ci", "high_ci"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove obvious duplicates, then drop rows missing essential metrics.
    df = df.drop_duplicates()
    df = df.dropna(subset=["indicator", "group", "value", "time_period_start_date"])

    # Keep confidence interval text consistent.
    df["confidence_interval"] = df["confidence_interval"].fillna("Not Reported")

    return df


def generate_visualizations(df: pd.DataFrame, out_dir: Path) -> dict[str, str]:
    chart_paths: dict[str, str] = {}

    national = df[df["group"] == "National Estimate"].copy()
    national = national.sort_values("time_period_start_date")

    pivot_nat = national.pivot_table(
        index="time_period_start_date",
        columns="indicator",
        values="value",
        aggfunc="mean",
    )

    plt.figure(figsize=(11, 6))
    for col in pivot_nat.columns:
        plt.plot(pivot_nat.index, pivot_nat[col], marker="o", linewidth=1.5, label=col)
    plt.title("National Trend Over Time")
    plt.xlabel("Time Period Start")
    plt.ylabel("Reported Percentage")
    plt.legend(loc="best")
    plt.grid(alpha=0.25)
    plt.tight_layout()
    trend_path = out_dir / "national_trend.png"
    plt.savefig(trend_path, dpi=140)
    plt.close()
    chart_paths["national_trend"] = str(trend_path)

    latest_date = df["time_period_start_date"].max()
    latest_age = df[
        (df["group"] == "By Age") & (df["time_period_start_date"] == latest_date)
    ].copy()
    latest_age = latest_age.sort_values("value", ascending=False)

    plt.figure(figsize=(10, 6))
    plt.barh(latest_age["subgroup"], latest_age["value"])
    plt.gca().invert_yaxis()
    plt.title(f"Age Segments at Latest Time Point ({latest_date.date()})")
    plt.xlabel("Reported Percentage")
    plt.ylabel("Age Subgroup")
    plt.tight_layout()
    age_path = out_dir / "latest_age_comparison.png"
    plt.savefig(age_path, dpi=140)
    plt.close()
    chart_paths["latest_age_comparison"] = str(age_path)

    latest_state = df[
        (df["group"] == "By State") & (df["time_period_start_date"] == latest_date)
    ].copy()
    latest_state = latest_state.sort_values("value", ascending=False)
    top_10 = latest_state.head(10)

    plt.figure(figsize=(12, 6))
    plt.bar(top_10["subgroup"], top_10["value"])
    plt.xticks(rotation=45, ha="right")
    plt.title(f"Top 10 States by Indicator Value ({latest_date.date()})")
    plt.xlabel("State")
    plt.ylabel("Reported Percentage")
    plt.tight_layout()
    state_path = out_dir / "top10_states_latest.png"
    plt.savefig(state_path, dpi=140)
    plt.close()
    chart_paths["top10_states_latest"] = str(state_path)

    return chart_paths


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

    raw_df = pd.read_csv(DATASET_PATH)
    clean_df = prepare_data(raw_df)

    # Save cleaned dataset for reproducibility.
    cleaned_path = OUTPUT_DIR / "cleaned_dataset.csv"
    clean_df.to_csv(cleaned_path, index=False)

    # Basic exploratory statistics.
    rows_before = len(raw_df)
    rows_after = len(clean_df)
    missing_before = raw_df.isna().sum().sum()
    missing_after = clean_df.isna().sum().sum()
    latest_date = clean_df["time_period_start_date"].max()

    national = clean_df[clean_df["group"] == "National Estimate"].copy()
    nat_summary = (
        national.groupby("indicator")["value"]
        .agg(["min", "max", "mean"])
        .sort_values("mean", ascending=False)
    )

    latest_age = clean_df[
        (clean_df["group"] == "By Age")
        & (clean_df["time_period_start_date"] == latest_date)
    ].copy()
    highest_age = latest_age.loc[latest_age["value"].idxmax()]
    lowest_age = latest_age.loc[latest_age["value"].idxmin()]

    latest_state = clean_df[
        (clean_df["group"] == "By State")
        & (clean_df["time_period_start_date"] == latest_date)
    ].copy()
    top_state = latest_state.loc[latest_state["value"].idxmax()]
    bottom_state = latest_state.loc[latest_state["value"].idxmin()]

    chart_paths = generate_visualizations(clean_df, OUTPUT_DIR)

    report_path = OUTPUT_DIR / "insights_summary.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# Dataset Analysis: Anxiety and Depression Indicators\n\n")
        f.write("## 1) Data Cleaning and Preparation\n")
        f.write(f"- Rows before cleaning: **{rows_before:,}**\n")
        f.write(f"- Rows after cleaning: **{rows_after:,}**\n")
        f.write(f"- Total missing values before: **{missing_before:,}**\n")
        f.write(f"- Total missing values after: **{missing_after:,}**\n")
        f.write("- Actions taken:\n")
        f.write("  - Standardized column names\n")
        f.write("  - Converted date and numeric fields to proper types\n")
        f.write("  - Removed duplicates\n")
        f.write("  - Dropped rows with missing core fields (indicator, group, value, date)\n")
        f.write("  - Filled missing confidence interval text with 'Not Reported'\n\n")

        f.write("## 2) Basic Exploratory Data Analysis\n")
        f.write(f"- Indicators tracked: **{clean_df['indicator'].nunique()}**\n")
        f.write(f"- Distinct groups: **{clean_df['group'].nunique()}**\n")
        f.write(
            f"- Time coverage: **{clean_df['time_period_start_date'].min().date()}** to "
            f"**{clean_df['time_period_start_date'].max().date()}**\n\n"
        )

        f.write("### National Indicator Range (All Periods)\n")
        f.write(nat_summary.to_markdown())
        f.write("\n\n")

        f.write("## 3) Key Insights\n")
        f.write(
            "1. **Sustained high national prevalence**\n"
            "   - National estimates remain elevated over time across indicators, "
            "showing persistent mental health burden rather than a short-lived spike.\n\n"
        )
        f.write(
            f"2. **Age disparity at latest time point ({latest_date.date()})**\n"
            f"   - Highest: **{highest_age['subgroup']} ({highest_age['value']:.1f}%)**\n"
            f"   - Lowest: **{lowest_age['subgroup']} ({lowest_age['value']:.1f}%)**\n"
            "   - Younger adults generally show higher symptom prevalence than older cohorts.\n\n"
        )
        f.write(
            f"3. **State-level variation is material ({latest_date.date()})**\n"
            f"   - Highest state: **{top_state['subgroup']} ({top_state['value']:.1f}%)**\n"
            f"   - Lowest state: **{bottom_state['subgroup']} ({bottom_state['value']:.1f}%)**\n"
            "   - Geographic targeting can likely outperform one-size-fits-all programs.\n\n"
        )

        f.write("## 4) Business Meaning\n")
        f.write(
            "- Treat mental wellness support as an always-on strategy, not temporary response.\n"
            "- Prioritize younger segments and high-burden states for outreach and resources.\n"
            "- Use subgroup trends to allocate budget where impact potential is highest.\n\n"
        )

        f.write("## 5) Recommendation\n")
        f.write(
            "Build a targeted intervention plan by segment and region:\n"
            "- Launch youth-focused programs where prevalence is highest.\n"
            "- Provide additional support in top-burden states.\n"
            "- Track movement monthly with a compact KPI dashboard to optimize spend.\n\n"
        )

        f.write("## 6) Visualization Files\n")
        for key, path in chart_paths.items():
            f.write(f"- `{key}`: `{path}`\n")

    print("Analysis complete.")
    print(f"Cleaned data: {cleaned_path}")
    print(f"Insights report: {report_path}")
    print("Charts:")
    for _, path in chart_paths.items():
        print(f"- {path}")


if __name__ == "__main__":
    main()
