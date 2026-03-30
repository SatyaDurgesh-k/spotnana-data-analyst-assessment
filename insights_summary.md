# Dataset Analysis: Anxiety and Depression Indicators

## 1) Data Cleaning and Preparation
- Rows before cleaning: **16,092**
- Rows after cleaning: **15,386**
- Total missing values before: **8,358**
- Total missing values after: **4,829**
- Actions taken:
  - Standardized column names
  - Converted date and numeric fields to proper types
  - Removed duplicates
  - Dropped rows with missing core fields (indicator, group, value, date)
  - Filled missing confidence interval text with 'Not Reported'

## 2) Basic Exploratory Data Analysis
- Indicators tracked: **3**
- Distinct groups: **9**
- Time coverage: **2020-04-23** to **2024-05-28**

### National Indicator Range (All Periods)
| indicator                                           |   min |   max |    mean |
|:----------------------------------------------------|------:|------:|--------:|
| Symptoms of Anxiety Disorder or Depressive Disorder |  20.7 |  42.6 | 33.4507 |
| Symptoms of Anxiety Disorder                        |  17   |  37.2 | 28.8681 |
| Symptoms of Depressive Disorder                     |  13.3 |  30.2 | 23.0957 |

## 3) Key Insights
1. **Sustained high national prevalence**
   - National estimates remain elevated over time across indicators, showing persistent mental health burden rather than a short-lived spike.

2. **Age disparity at latest time point (2024-05-28)**
   - Highest: **18 - 29 years (33.2%)**
   - Lowest: **70 - 79 years (5.7%)**
   - Younger adults generally show higher symptom prevalence than older cohorts.

3. **State-level variation is material (2024-05-28)**
   - Highest state: **Kentucky (24.6%)**
   - Lowest state: **Nebraska (8.4%)**
   - Geographic targeting can likely outperform one-size-fits-all programs.

## 4) Business Meaning
- Treat mental wellness support as an always-on strategy, not temporary response.
- Prioritize younger segments and high-burden states for outreach and resources.
- Use subgroup trends to allocate budget where impact potential is highest.

## 5) Recommendation
Build a targeted intervention plan by segment and region:
- Launch youth-focused programs where prevalence is highest.
- Provide additional support in top-burden states.
- Track movement monthly with a compact KPI dashboard to optimize spend.

## 6) Visualization Files
- `national_trend`: `analysis_output\national_trend.png`
- `latest_age_comparison`: `analysis_output\latest_age_comparison.png`
- `top10_states_latest`: `analysis_output\top10_states_latest.png`
