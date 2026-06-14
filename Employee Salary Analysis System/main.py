import pandas as pd
import matplotlib.pyplot as plt

# Employee Dataset
data = {
    "Employee": ["Lokesh", "Ram", "Manju", "Vignesh", "Suresh"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [60000, 40000, 70000, 80000, 45000]
}

# Create DataFrame
df = pd.DataFrame(data)

print("========== EMPLOYEE SALARY ANALYSIS ==========")

# Basic Statistics
print("\nTotal Employees:", len(df))
print("Average Salary:", df["Salary"].mean())
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())

# Highest Paid Employee
highest_paid = df[df["Salary"] == df["Salary"].max()]

print("\n========== HIGHEST PAID EMPLOYEE ==========")
print(highest_paid)

# Employees Above Average Salary
avg_salary = df["Salary"].mean()

above_avg_salary = df[df["Salary"] > avg_salary]

print("\n========== EMPLOYEES ABOVE AVERAGE SALARY ==========")
print(above_avg_salary)

# Department-wise Salary Analysis
print("\n========== DEPARTMENT-WISE SALARY ANALYSIS ==========")

dept_salary_analysis = df.groupby("Department")["Salary"].agg(
    ["count", "sum", "mean", "max", "min"]
)

print(dept_salary_analysis)

# Department-wise Employee Count
print("\n========== EMPLOYEES PER DEPARTMENT ==========")

print(df["Department"].value_counts())

# Salary Grade Assignment
def salary_grade(salary):
    if salary >= 75000:
        return "A"
    elif salary >= 50000:
        return "B"
    else:
        return "C"

df["Salary_Grade"] = df["Salary"].apply(salary_grade)

# Employee Ranking
df["Rank"] = (
    df["Salary"]
    .rank(ascending=False, method="dense")
    .astype(int)
)

# Top 3 Highest Paid Employees
print("\n========== TOP 3 HIGHEST PAID EMPLOYEES ==========")

top_3 = df.sort_values(
    by="Salary",
    ascending=False
).head(3)

print(top_3)

# Final Report
print("\n========== FINAL EMPLOYEE REPORT ==========")

print(df)

# Export CSV Report
df.to_csv("employee_salary_report.csv", index=False)

print("\nReport saved successfully as 'employee_salary_report.csv'")

# ----------------------------------
# Visualization 1: Salary Bar Chart
# ----------------------------------

plt.figure(figsize=(8, 5))

plt.bar(df["Employee"], df["Salary"])

plt.title("Employee Salary Analysis")
plt.xlabel("Employees")
plt.ylabel("Salary")

plt.savefig("employee_salary_chart.png")

plt.show()

# ----------------------------------
# Visualization 2: Salary Distribution
# ----------------------------------

plt.figure(figsize=(8, 5))

plt.hist(df["Salary"])

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.savefig("salary_distribution.png")

plt.show()

print("\nCharts saved successfully:")
print("1. employee_salary_chart.png")
print("2. salary_distribution.png")