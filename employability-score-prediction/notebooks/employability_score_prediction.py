import numpy as np
import pandas as pd
import gspread
from google.colab import auth
from google.auth import default
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error

# 1. Create student data
np.random.seed(42)
n = 500
students = pd.DataFrame({
    "cgpa": np.round(np.random.uniform(5, 9.8, n), 2),
    "backlogs": np.random.randint(0, 5, n),
    "internships": np.random.randint(0, 4, n),
    "projects": np.random.randint(0, 6, n),
    "certifications": np.random.randint(0, 6, n),
    "aptitude": np.random.randint(30, 100, n),
    "communication": np.random.randint(30, 100, n),
    "technical_skill": np.random.randint(30, 100, n),
    "problem_solving": np.random.randint(30, 100, n),
})

raw = (students.cgpa * 6 + students.aptitude * 0.25 + students.communication * 0.25
       + students.technical_skill * 0.30 + students.problem_solving * 0.20
       + students.internships * 5 + students.projects * 2.5
       + students.certifications * 2 - students.backlogs * 6
       + np.random.normal(0, 5, n))
# Scale raw points to a 0-100 employability score
students["employability_score"] = ((raw - raw.min()) / (raw.max() - raw.min()) * 100).round(1)

# 2. Train model (regression, since the target is a score)
X = students.drop("employability_score", axis=1)
y = students["employability_score"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)
pred_test = model.predict(X_test)
print("R2 Score :", round(r2_score(y_test, pred_test), 3))
print("MAE      :", round(mean_absolute_error(y_test, pred_test), 2), "points")

# 3. Build report tables
report = students.copy()
report.insert(0, "student_id", range(1, len(report) + 1))
report["predicted_score"] = model.predict(X).round(1)
report["category"] = pd.cut(report["predicted_score"], bins=[-1, 40, 60, 75, 101],
                            labels=["Needs Training", "Developing", "Employable", "Highly Employable"]).astype(str)
report["cgpa_band"] = pd.cut(report["cgpa"], bins=[0, 6.5, 7.5, 8.5, 10],
                             labels=["Below 6.5", "6.5-7.5", "7.5-8.5", "Above 8.5"]).astype(str)
imp = pd.DataFrame({"skill": X.columns, "importance": model.feature_importances_.round(3)})
imp = imp.sort_values("importance", ascending=False)

# 4. Connect to Google Sheets
auth.authenticate_user()
creds, _ = default()
gc = gspread.authorize(creds)

try:
    sh = gc.open("employability_dashboard_data")
    ws1 = sh.worksheet("report")
    ws2 = sh.worksheet("importance")
except gspread.SpreadsheetNotFound:
    sh = gc.create("employability_dashboard_data")
    ws1 = sh.sheet1
    ws1.update_title("report")
    ws2 = sh.add_worksheet(title="importance", rows=20, cols=5)
    sh.share(None, perm_type="anyone", role="reader")

def push(ws, df):
    ws.clear()
    data = [df.columns.tolist()] + df.astype(str).values.tolist()
    ws.update(range_name="A1", values=data, value_input_option="USER_ENTERED")

push(ws1, report)
push(ws2, imp)

base = f"https://docs.google.com/spreadsheets/d/{sh.id}/export?format=csv"
print("\nReport link    :", base + f"&gid={ws1.id}")
print("Importance link:", base + f"&gid={ws2.id}")
