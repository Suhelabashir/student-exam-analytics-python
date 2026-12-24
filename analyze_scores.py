import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("exam_scores.csv")
print("=== Raw Data Loaded ===")
print(df)

# 2. Data Cleaning: Fill missing exam scores with the subject average
subjects = ["Algebra", "Geometry", "Trigonometry", "Calculus"]
for subject in subjects:
    df[subject] = df[subject].fillna(df[subject].mean().round(1))

# 3. Calculate Student Averages & Status
df["Average"] = df[subjects].mean(axis=1).round(1)
df["Status"] = df["Average"].apply(lambda x: "Needs Support" if x < 60 else "Pass")

# 4. Subject-wise Analysis
subject_averages = df[subjects].mean().round(1)
weakest_subject = subject_averages.idxmin()

print("\n=== Subject Averages ===")
print(subject_averages)
print(f"\nWeakest Subject Overall: {weakest_subject} ({subject_averages[weakest_subject]}%)")

print("\n=== Students Needing Support (< 60%) ===")
at_risk = df[df["Status"] == "Needs Support"][["Student_ID", "Name", "Average"]]
print(at_risk if not at_risk.empty else "None")

# 5. Export Cleaned Report
df.to_csv("cleaned_exam_report.csv", index=False)
print("\nSaved cleaned report to 'cleaned_exam_report.csv'")

# 6. Create and Save a Bar Chart
plt.figure(figsize=(8, 5))
subject_averages.plot(kind="bar", color=["#2b6cb0", "#38a169", "#d69e2e", "#e53e3e"])
plt.title("Average Score by Mathematics Topic")
plt.ylabel("Average Score (%)")
plt.xlabel("Topic")
plt.ylim(0, 100)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("subject_averages_chart.png")
print("Saved chart to 'subject_averages_chart.png'")
