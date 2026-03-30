# Customer Purchase & Engagement Analysis Challenge Submission

> Note: The provided dataset in this folder contains mental health engagement indicators (`Indicators_of_Anxiety_or_Depression.csv`), not purchase transactions.  
> The analysis below follows the requested workflow (cleaning, EDA, insights, visuals, recommendations) using the available data.

## Submission Date and Deadline

- **Submission created on:** 2026-03-30
- **Deadline (7 days from today):** 2026-04-06

## Objective Covered

This project analyzes the sample dataset to identify trends, patterns, and practical business actions that improve decision-making.

## Files Included

- `Indicators_of_Anxiety_or_Depression.csv` - Original dataset
- `analysis.py` - Reproducible Python analysis script
- `analysis_submission.ipynb` - Single executed notebook with code + outputs under each cell
- `analysis_output/cleaned_dataset.csv` - Cleaned dataset
- `analysis_output/cleaned_dataset_from_notebook.csv` - Cleaned dataset exported from notebook
- `analysis_output/insights_summary.md` - Written findings and interpretation
- `analysis_output/national_trend.png` - National trend chart over time
- `analysis_output/latest_age_comparison.png` - Latest age-segment comparison chart
- `analysis_output/top10_states_latest.png` - Top 10 states chart for latest period
- `dashboard.html` - Small visual dashboard (bonus)

## What Was Done

### 1) Data Cleaning and Preparation

- Standardized column names
- Parsed date fields and numeric metrics
- Removed duplicates
- Dropped rows with missing core fields (indicator, group, value, start date)
- Filled missing confidence interval text with `Not Reported`

### 2) Exploratory Data Analysis (EDA)

- Examined coverage by indicator, subgroup type, and timeline
- Evaluated national trends over time
- Compared latest-period segment performance by age and state

### 3) Key Insights (From `analysis_output/insights_summary.md`)

1. **Sustained high national prevalence** across key indicators over time.
2. **Large age gap** in latest period: younger adults (18-29) show the highest rates.
3. **Strong geographic variation** by state, suggesting targeted regional strategy is better than a generic approach.

### 4) Business Meaning

- Mental wellness support should be continuous, not one-off.
- High-risk segments and regions should receive focused outreach and resources.
- Segment-level tracking should guide budget allocation and program priorities.

### 5) Recommendation

Implement a targeted intervention strategy:

- Focus campaigns/resources on highest-need age segments.
- Prioritize high-burden states with localized programs.
- Monitor performance with a compact KPI dashboard and adjust monthly.

## How to Reproduce

1. Ensure Python 3.10+ is installed.
2. Install dependencies:
   - `pip install pandas matplotlib tabulate`
3. Run:
   - `python analysis.py`
4. Open and review:
   - `analysis_submission.ipynb` (primary submission notebook with embedded outputs)
   - `analysis_output/` charts/files and `dashboard.html` (bonus).

## Notes

- This repository is ready to publish as a public GitHub repository or share via Google Drive/shareable link per assignment instructions.
