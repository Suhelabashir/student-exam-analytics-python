# Student Exam Analytics (Python, Pandas & Matplotlib)

Automated exam-score cleaning, subject-level analytics, at-risk student flagging, and chart generation built for academic reporting workflows.

## What This Project Does
- Loads raw student exam scores from `exam_scores.csv`.
- Imputes missing subject scores (`NaN` / blank cells) using each subject's rounded mean so averages remain intact.
- Computes each student's overall average and assigns `Pass` or `Needs Support` (`< 60%`).
- Identifies the weakest mathematics topic across the cohort and lists students needing intervention.
- Exports `cleaned_exam_report.csv` and saves a bar chart to `subject_averages_chart.png`.

## Key Findings (Sample Run)
- **Subject Averages:** Algebra (`76.5`), Geometry (`73.4`), Trigonometry (`75.8`), Calculus (`69.0`)
- **Weakest Topic Overall:** Calculus (`69.0%`)
- **Students Needing Support (< 60%):** Hamza Tariq (ID `106`, Average `43.8`)
- **Imputation Check:** Missing Trigonometry entries (such as Usman Siddiqui's and Bilal Ahmed's) were imputed at `75.8`, and Omar Raza's missing Geometry score was imputed at `73.4`.
![Average Score by Mathematics Topic](subject_averages_chart.png)

## Project Files
- `analyze_scores.py` — Data cleaning, summary metrics, CSV export, and chart script
- `exam_scores.csv` — Sample raw dataset with missing values
- `cleaned_exam_report.csv` — Cleaned scores with `Average` and `Status` columns
- `subject_averages_chart.png` — Bar chart of average scores by mathematics topic

## How to Run
1. Open the project folder in VS Code and open the integrated terminal (`Ctrl + ~` or **Terminal → New Terminal**).
2. Install dependencies:
   ```bash
   pip install pandas matplotlib
