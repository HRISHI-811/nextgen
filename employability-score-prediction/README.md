# Student Employability Score Prediction

Predict a 0–100 employability score for students with a Random Forest model in Google Colab, push the results to Google Sheets, and visualise them in a Power BI dashboard.

**Colab notebook:** https://colab.research.google.com/drive/1i6CHi-HtOFVVpjATqfp4CZJdAgdW_Ci3

## Project structure

```
employability-score-prediction/
├── README.md
├── notebooks/
│   └── employability_score_prediction.py   # Colab script (data, model, Google Sheets push)
└── dashboard/
    └── placement_pr.pbix                    # Power BI dashboard
```

## How it works

1. **Data:** 500 synthetic student records with `cgpa`, `backlogs`, `internships`, `projects`, `certifications`, `aptitude`, `communication`, `technical_skill`, `problem_solving`.
2. **Target:** `employability_score` (0–100) built from a weighted formula plus random noise.
3. **Model:** `RandomForestRegressor` (80/20 split), evaluated with R² and MAE.
4. **Output tables:**
   - `report`: one row per student with `predicted_score`, `category` and `cgpa_band`
   - `importance`: feature importance for each skill
5. **Google Sheets:** both tables are written to a sheet named `employability_dashboard_data`, and CSV export links are printed.
6. **Power BI:** loads the CSV link(s) and refreshes when the sheet changes.

### Employability categories

| Predicted score | Category |
|---|---|
| Below 40 | Needs Training |
| 40–60 | Developing |
| 60–75 | Employable |
| Above 75 | Highly Employable |

## How to run

1. Open the Colab notebook (or paste `notebooks/employability_score_prediction.py` into a new notebook).
2. Run all cells and approve the Google sign-in prompt.
3. Copy the **Report link** printed at the end.
4. Open `dashboard/placement_pr.pbix` in Power BI Desktop.
5. Go to **Transform data → Source** and replace the file path with `Web.Contents("<your report link>")`.
6. Click **Close & Apply**, then **Refresh** whenever the sheet changes.

> Each Colab run overwrites the sheet, so re-running updates the dashboard after a refresh. Do not commit your own sheet link or ID if the data is private.

## Dashboard contents

Cards, donut chart (students per category), column charts (average score by CGPA band, score histogram), bar chart (students per category), 100% stacked column (category by CGPA band), line chart (score trend), funnel (categories) and a student table.

## Reusable prompt

> Write a complete, working Google Colab Python script for "Student Employability Score Prediction". Generate 500 synthetic student records with these columns: cgpa, backlogs, internships, projects, certifications, aptitude, communication, technical_skill, problem_solving. Create a realistic employability_score (0–100) from a weighted formula plus random noise. Train a RandomForestRegressor with an 80/20 split and print R² and MAE. Build a report table with student_id, predicted_score, an employability category (Needs Training / Developing / Employable / Highly Employable) and a cgpa_band. Build a feature-importance table. Authenticate with Google Colab, create or open a Google Sheet named "employability_dashboard_data" with worksheets "report" and "importance", push both tables using gspread, and print public CSV export links for each sheet so they can feed a Looker Studio or Power BI dashboard. Keep the code clean, commented, and runnable top to bottom without edits.

## Tech stack

Python, pandas, NumPy, scikit-learn, gspread, Google Colab, Google Sheets, Power BI Desktop.

## Notes

- All data is synthetic and for demonstration only.
- The sheet is shared as "anyone with the link can view" so Power BI can read it. Remove `sh.share(...)` in the script if you use real student data.
