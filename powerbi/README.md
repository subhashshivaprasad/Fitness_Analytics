# Power BI Setup

1. Open **Power BI Desktop**.
2. **Get Data** → *Text/CSV* → select `data/processed/modeling_dataset.csv`.
3. In **Model** view, set `week_start` as a Date and mark as a Date Table if needed.
4. Apply the custom theme: **View** → **Themes** → **Browse for themes** → select `powerbi/theme.json`.
5. Create visuals:
   - Line chart: `week_start` vs `active_minutes (Average)`
   - Card KPIs: `Clicked Rate`, `Workouts Sum`
   - Bar chart: Feature importances (import `feature_importance.csv`)

## Suggested DAX Measures

```DAX
Clicked Rate = AVERAGE('modeling_dataset'[recommendation_click])
Weekly Clicked (Binary) = AVERAGE('modeling_dataset'[clicked_week])

Active Minutes Avg = AVERAGE('modeling_dataset'[active_minutes])
Steps Avg = AVERAGE('modeling_dataset'[steps])
Workouts Sum = SUM('modeling_dataset'[workouts])

YoY Clicked Rate = 
VAR Curr = [Clicked Rate]
VAR Prev = CALCULATE([Clicked Rate], DATEADD('modeling_dataset'[week_start], -52, WEEK))
RETURN DIVIDE(Curr - Prev, Prev)

7d Moving Avg Active Minutes =
AVERAGEX(
    DATESINPERIOD('modeling_dataset'[week_start], MAX('modeling_dataset'[week_start]), -7, DAY),
    [Active Minutes Avg]
)
```

> Optional: Connect to SQL Server instead of CSV by using **Get Data → SQL Server** and pulling from `dbo.vw_UserWeek`.
