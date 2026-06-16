import pandas as pd
import numpy as np

university = pd.DataFrame({
    "student_id": [201, 202, 203, 204, 205, 206, 207, 208, 209, 210],
    "name": ["Abel", "Sara", None, "John", "Marta", None, "David", "Helen", "Tom", None],
    "department": ["CS", "IT", "CS", None, "SE", "IT", "SE", None, "CS", "IT"],
    "gpa": [3.5, 3.8, np.nan, 2.9, 3.7, np.nan, 3.2, 3.4, 3.9, np.nan],
    "scholarship": [5000, np.nan, 3000, 2000, np.nan, 4000, 3500, np.nan, 5000, np.nan]
})

print("--- Original DataFrame ---")
print(university, "\n")

# Data Cleaning

# 1. Count missing values

missing_values = university.isnull().sum()
print("1. Missing value counts per column:")
print(missing_values, "\n")

# 2. Calculate missing-value percentages

missing_percentages = (university.isnull().sum() / len(university)) * 100
print("2. Missing value percentages per column:")
print(missing_percentages, "\n")

# 3. Replace missing names with "Unknown"

university["name"] = university["name"].fillna("Unknown")
print("3: Filled Missing Names with unknown")
print(university[["student_id", "name"]], "\n")

# 4. Replace missing departments using mode

dept_mode = university["department"].mode()[0]
university["department"] = university["department"].fillna(dept_mode)

print(f"4: Filled Missing Departments (Using Mode: {dept_mode}) ---")
print(university[["student_id", "department"]], "\n")

# 5. Replace missing GPA values using median

gpa_median = university["gpa"].median()
university["gpa"] = university["gpa"].fillna(gpa_median)

print(f"5: Filled Missing GPAs (Using Median: {gpa_median}) ---")
print(university[["student_id", "gpa"]], "\n")

# 6. Replace missing scholarships with zero
university["scholarship"] = university["scholarship"].fillna(0)

print("--- Step 6: Filled Missing Scholarships (Using 0) ---")
print(university[["student_id", "scholarship"]], "\n")


# Final Check: Print the whole cleaned DataFrame

print("   FINAL CLEANED UNIVERSITY DATA    ")
print(university)


# Data Analysis

# 7. Count students by department

dept_counts = university["department"].value_counts()
print("7. Student counts by department:")
print(dept_counts, "\n")

# 8. Count scholarship recipients 

scholarship_recipients = (university["scholarship"] > 0).sum()
print(f"8. Number of scholarship recipients: {scholarship_recipients}\n")

# 9. Find the highest GPA

highest_gpa = university["gpa"].max()
print(f"9. Highest GPA: {highest_gpa}\n")

# 10. Find the lowest GPA

lowest_gpa = university["gpa"].min()
print(f"10. Lowest GPA: {lowest_gpa}\n")

# 11. Calculate average GPA

average_gpa = university["gpa"].mean()
print(f"11. Average GPA: {average_gpa:.2f}\n")

# 12. Calculate total scholarship amount

total_scholarship = university["scholarship"].sum()
print(f"12. Total scholarship amount: {total_scholarship:,}")

