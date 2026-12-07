# Student Performance Analysis

## Project Overview

This beginner-friendly data science project explores student mathematics performance using Python. It examines grades, study-time categories, school absences, and other student attributes to identify patterns in academic performance.

The project demonstrates a complete introductory data analysis workflow: loading data, inspecting and validating it, performing exploratory data analysis (EDA), creating visualizations, and communicating findings.

## Dataset

- **Name:** UCI Student Performance Dataset
- **Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/320/student-performance)
- **File used:** `student-mat.csv`
- **Records:** 395 students
- **Attributes:** 33

The dataset contains student information from two Portuguese schools. The Mathematics file is used in this project. Grades G1, G2, and G3 represent the first-period, second-period, and final grades, respectively, on a 0-to-20 scale.

## Project Objectives

- Inspect the dataset's structure, columns, and data types.
- Check for missing values and duplicate records.
- Summarize student grades using descriptive statistics.
- Calculate pass/fail counts and percentages.
- Explore how study-time categories relate to final grades.
- Explore the relationship between absences and final grades.
- Compare average grades across G1, G2, and G3.
- Examine correlations among selected variables.
- Present findings with charts and a concise written report.

## Questions Explored

1. What are the average, median, highest, and lowest final grades?
2. What percentage of students pass under the project's pass threshold?
3. How do average final grades differ across study-time categories?
4. Are absences associated with final grades?
5. How do average grades change from G1 to G3?
6. What correlations appear among study time, failures, absences, and grades?

## Pass/Fail Definition

For this analysis, a final grade (G3) of 10 or higher is classified as **Pass**; a grade below 10 is classified as **Fail**.

This is an analytical threshold for this project and should not be assumed to represent every school's grading policy.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- JupyterLab / Anaconda

## Project Structure

```text
student-performance-analysis/
│
├── data/
│   └── student-mat.csv
│
├── notebooks/
│   └── student_performance_analysis.ipynb
│
├── outputs/
│   ├── final_grade_distribution.png
│   ├── studytime_vs_grade.png
│   ├── absences_vs_grade.png
│   ├── grade_progression.png
│   ├── correlation_heatmap.png
│   ├── student_performance_cleaned.csv
│   ├── studytime_analysis.csv
│   └── correlation_analysis.csv
│
├── README.md
└── requirements.txt
```

## Analysis Workflow

1. Load the semicolon-separated CSV file with Pandas.
2. Inspect the first rows, dimensions, column names, and data types.
3. Check missing values and duplicate rows.
4. Review descriptive statistics for numerical columns.
5. Create a Pass/Fail result column using G3.
6. Calculate grade summaries and pass/fail percentages.
7. Identify students with the highest and lowest final grades.
8. Group and compare grades by study-time category.
9. Visualize absences against final grades.
10. Compare average G1, G2, and G3 grades.
11. Calculate and visualize correlations among selected variables.
12. Export charts and analysis tables to the outputs folder.
13. Write conclusions based on the results produced by the notebook.

## Key Findings

Complete this section after running the notebook. Record actual results rather than inserting expected or guessed values.

- **Average final grade (G3):**
- **Median final grade (G3):**
- **Pass percentage using the threshold above:**
- **Study-time category with the highest average G3:**
- **Observed pattern between absences and G3:**
- **Average-grade trend from G1 to G3:**
- **Other notable observations:**

## Limitations and Responsible Interpretation

- The dataset represents students from two schools in Portugal; results may not generalize to other schools or countries, including Nepal.
- The analysis is observational. Associations do not establish that one factor causes a change in grades.
- The `studytime` variable is a category code, not an exact number of study hours. Interpret it according to the dataset's category definitions.
- G1 and G2 are earlier grades from the same course and are closely related to G3. Their correlation with the final grade should be interpreted with that context in mind.
- Student records are included for educational analysis. Avoid using the results to make unsupported judgments about individual students.

## How to Run

1. Install Anaconda and launch JupyterLab.
2. Download the dataset from the UCI source listed above.
3. Place `student-mat.csv` in the project's `data/` folder.
4. Open `notebooks/student_performance_analysis.ipynb` in JupyterLab.
5. Run the notebook cells from top to bottom.
6. Confirm that the `outputs/` folder contains the generated charts and CSVs.

If the dataset is read as a single column, ensure the notebook uses:

```python
pd.read_csv("../data/student-mat.csv", sep=";")
```

## Requirements

The notebook uses:

- pandas
- numpy
- matplotlib
- seaborn
- jupyterlab

Install with Anaconda Prompt, if needed:

```bash
conda install pandas numpy matplotlib seaborn jupyterlab
```

Alternatively, install the requirements using pip:

```bash
pip install -r requirements.txt
```

## Author

- **Name:** Sahil Gupta
- **GitHub:** [imsahilgupta](https://github.com/imsahilgupta)

## Acknowledgments

Dataset provided by the UCI Machine Learning Repository:

[UCI Student Performance Dataset](https://archive.ics.uci.edu/dataset/320/student-performance)