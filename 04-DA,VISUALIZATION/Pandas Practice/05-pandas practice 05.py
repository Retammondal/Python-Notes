import pandas as pd

data = {
    'Employee': ['Amit', 'Rahul', 'Priya', 'Sneha', 'Karan',
                 'Neha', 'Rohan', 'Pooja', 'Arjun', 'Meera'],
    'Department': ['IT', 'HR', 'IT', 'HR', 'Finance',
                   'IT', 'Finance', 'HR', 'Finance', 'IT'],
    'Gender': ['Male', 'Male', 'Female', 'Female', 'Male',
               'Female', 'Male', 'Female', 'Male', 'Female'],
    'Salary': [50000, 40000, 70000, 60000, 45000,
               75000, 55000, 50000, 65000, 80000],
    'Experience': [3, 2, 6, 5, 2, 7, 4, 3, 6, 8],
    'Performance': [85, 70, 95, 90, 75, 98, 80, 88, 92, 96]
}

df = pd.DataFrame(data)
# ====================================================================================
# Ques : Find the average salary,total salary, no. of employees, max,min salary in each Department?
result = df.groupby("Department").agg(
    Total_Salary = ("Salary", 'sum'),
    Avg_Salary = ("Salary", 'mean'),
    Max_Salary = ("Salary", 'max'),
    Min_Salary = ("Salary", 'min'),
    Employee_No = ("Employee", 'count')
)
print(result)

# Ques : Which dept performed the best?
# I think department where avg performance will be high
result = df.groupby("Department")["Performance"].mean().reset_index()
max_performance = result[result["Performance"] == result["Performance"].max()]
print(max_performance)
print("Top Performance :",max_performance["Department"].iloc[0])

# Ques : Which dept has better Work Experience?
result = (df.groupby("Department")["Experience"]
        .mean()
        .reset_index()
        .round()
        .sort_values("Experience", ascending=False))
print(result)

# Ques : Count the number of male and female employees?
result = df.groupby("Gender")["Employee"].count()
print(result)

# Ques : In this company, which gender has more Earning potential?
# Who have more average performance..
result = df.groupby("Gender")["Performance"].mean().reset_index()
print(result)

# * Ques : Which dept gives the highest earning potential to which gender?
result = df.groupby(["Department", "Gender"])["Performance"].mean().reset_index()
print(result)
index = result.groupby("Department")["Performance"].idxmax()
print(index)
result = result.loc[index]
print(result)

#---------------------------------------------------------------------------
# * CONCEPT: df.loc[rows, columns]

# * df.loc[list_or_series_of_row_labels, ["Col1", "Col2"]]

# * rows    -> Single index label, list/Series of labels, or boolean condition
# * columns -> Single column name or list of column names

# * ":" means select all rows or columns
#---------------------------------------------------------------------------

# Ques : Find the average salary and avg performance for each dept and gender combination?
result = df.groupby(["Department", "Gender"]).agg({
    "Salary" : ["mean"],
    "Performance" : ["mean"]
})
print(result)
result = df.groupby(["Department", "Gender"])[["Salary", "Performance"]].mean()
print(result)

# Ques : Identify departments where average salary >= 55000?
result = df.groupby("Department")["Salary"].mean()
final = result[result >= 55000].reset_index()
print(final)

# -----------------------------------------------------------------------
# Ques : Calculate difference b/w highest and lowest salary in each department?
result = df.groupby("Department").agg(
    max_salary=("Salary", "max"),
    min_salary=("Salary", "min")
).reset_index()
result["Diff"] = result["max_salary"] - result["min_salary"]
result = result.drop(columns=["max_salary", "min_salary"])
print(result)

# Mentos Method :
def salary_difference(values):
    return values.max() - values.min()
result = df.groupby("Department")["Salary"].agg(salary_difference)
print(result)


# -----------------------------------------------------------------------
# Ques : Calculater the % difference b/w the max and mi marks in each branch?
def perc_diff(values):
    return (values.max() - values.min()) * 100 / values.min()
result = df.groupby("Department")["Salary"].agg(perc_diff)
print(result)

# But what if we want to add the deparment average salary beside every employee's original salary
# transform() performs a calculation on each group but returns a result for every original row.

df["Dept_avg"] = df.groupby("Department")["Salary"].transform("mean")
print(df)

# -----------------------------------------------------------------------
# Ques : Find the Highest Performance score in each department?
result = df.groupby("Department")["Performance"].max()
print(result)

# -----------------------------------------------------------------------
# * Ques : Identify the empmloyee who achievved the highest performance in each department?
result = df.loc[df.groupby("Department")["Performance"].idxmax()]
print(result)

# Ques : Create a report with average salary, max, min salary and employee count for each dept?
result = df.groupby("Department").agg(
    avg_salary=("Salary", "mean"),
    max_salary=("Salary", "max"),
    min_salary=("Salary", "min"),
    emp_count=("Employee", "count"),
).reset_index()
print(result)

# -----------------------------------------------------------------------
# * Ques : How much away is the emmployee's salary from it's department high paid employee?
def check(values):
    return values.max() - values
df["diff"] = df.groupby("Department")["Salary"].transform(check)
# groupby("Department") groups employees by department.
# ["Salary"] selects their salaries.
# values.max() finds the highest salary in each department.
# values.max() - values calculates each employee's salary difference.
print(df)

# -----------------------------------------------------------------------
# Ques : Add the Number of employees in each dept beside every employee?
df["Emp_count_dept"] = df.groupby("Department")["Employee"].transform("nunique")
print(df[["Employee", "Department", "Emp_count_dept"]])

# * Ques : Filter departments with at least 3 employees?
result = df[df["Emp_count_dept"] > 3]
print(result)

# Mentos Method : Group + Filter
result = df.groupby("Department").filter(lambda group: len(group)>3)
print(result)

# Ques : Filter departments where average salary is above 55000?
result = df.groupby("Department").filter(lambda group: group["Salary"].mean() > 55000)
print(result)

# -----------------------------------------------------------------------
# * Ques : FInd the highest paid employee in each department?
result = df.loc[df.groupby("Department")["Salary"].idxmax(), ["Employee", "Department", "Gender", "Salary"]]
print(result)

# * Method 2 :
# We are somehow creating it's dept max inside and comparing with that...
result = df[
    df["Salary"] == df.groupby("Department")["Salary"].transform("max")
]
print(result[["Employee", "Department", "Gender", "Salary"]])

# -----------------------------------------------------------------------
# * Ques : Find the lowest paid employee in each dept?
# * Learnt .apply() 
def lowest_paid(group):
    return group.loc[group["Salary"].idxmin()]
result = df.groupby("Department").apply(lowest_paid)

# -----------------------------------------------------------------------
# * Ques : Write Department Score = Avg salary + Avg performance / 2
def operation(group):
    return (group["Salary"].mean() + group["Performance"].mean())/2
result = df.groupby("Department").apply(operation)
print(result)

