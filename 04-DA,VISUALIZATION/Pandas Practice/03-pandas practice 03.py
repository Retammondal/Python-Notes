import pandas as pd
import numpy as np

print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
data = {
    'Study_Hours': [1, 2, 3, 4, 5, 6, 7, 8],
    'Marks': [35, 40, 50, 55, 65, 70, 80, 90],
    'Sleep_Hours': [8, 7, 8, 6, 7, 6, 5, 5],
    'Name': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan', 'Rahul', 'Sneha', 'Karan'],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'IT', 'IT', 'Finance', 'IT']
}

df = pd.DataFrame(data)

# What will happen if we apply describe in this dataframe where strings also present
print(df.describe())        # --> will only give datas in Numeric columns only
print(df.describe(include ='str'))              # only give string related obvious min,max, 25%..these will be skipped
print(df.describe(include = "all"))             # Give all obvious min,max, 25%..these will be NaN

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan',
                'Neha', 'Rohit', 'Anjali', 'Vikas', 'Pooja'],
    'Study_Hours': [2, 3, 4, 6, 2, 7, 5, 3, 6, 5],
    'Attendance': [65, 75, 80, 95, 60, 98, 85, 70, 90, 88],
    'Maths': [45, 67, 78, 89, 56, 90, 72, 65, 81, 77],
    'Science': [55, 72, 80, 85, 60, 95, 75, 68, 83, 79],
    'English': [60, 70, 75, 90, 65, 88, 78, 72, 80, 82]
}

df = pd.DataFrame(data)

# Find the Average Marks in each Students?
avg = np.round(df[["Maths","Science", "English"]].mean(axis=1),2)
df["avg_marks"] = avg
print(df)

# Find the Average marks in each Subject?
subject_df = df[["Maths","Science", "English"]]
avg_series = subject_df.mean(axis=0)
print(avg_series)
for key,value in avg_series.items():
    print(f"{key} Subject has avg marks : {value}")

# Find the total marks for each Student?
df["total"] = subject_df.sum(axis=1).round(2)
print(df)

# Find the Highest Performing Student?
print(df[df["total"] == df["total"].max()]["Student"])          # Give the name Series
print(df[df["total"] == df["total"].max()]["Student"].iloc[0])  # Give the first value

# Calculate median and mode of Maths marks?
print(df["Maths"].median())
print("Mode:", df["Maths"].mode())

# Find the variance in Math marks?
std = df["Maths"].std().round(2)
var = df["Maths"].var().round(2)
print("Variance : ", var)
print("Std Deviation : ", std)

# Find Students scoring above 75 percentile?
score_75 = df["total"].quantile(0.75)
print(df["Student"][df["total"]>score_75])

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
import pandas as pd

data = {
    'Product': ['Laptop', 'Mobile', 'Tablet', 'Laptop', 'Mobile'],
    'Quantity': [2, 5, 3, 1, 4],
    'Price': [50000, 20000, 15000, 50000, 20000]
}

df = pd.DataFrame(data)

# Ques : Revenue for Each product
df["Revenue"] = df.prod(axis=1, numeric_only=True)
print(df)

# Ques : Calculate Total Revenue, Average Revenue
print("Total Revenue :", df["Revenue"].sum())
print("Average Revenue :", df["Revenue"].mean())

# Ques : Details of Highest and Lowest Revenue products?
print("Highest Revenue Product Details:")
print(df[df["Revenue"]==df["Revenue"].max()])

print("Lowest Revenue Product Details:")
print(df[df["Revenue"]==df["Revenue"].min()])

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
data = {
    'Employee': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'],
    'Salary': [25000, 30000, 35000, 40000, 45000, 50000, 55000, 100000],
    'Experience': [1, 2, 3, 4, 5, 6, 7, 10],
    'Performance': [60, 65, 70, 75, 80, 85, 90, 95]
}

df = pd.DataFrame(data)

# Ques : Calculate avg salary of Employees?
print("Avg Salary of employees : ", df["Salary"].mean())

# Ques : Find the median salary?
print("Median Salary of employees : ", df["Salary"].median())

# Find the minimum and maximum salary?
print("Maximum Salary :", df["Salary"].max())
print("Minimum Salary :", df["Salary"].min())

# Find the Standard Deviation, variance of Salaries?
print("Std deviation :", df["Salary"].std().round(2))
print("Variance :", df["Salary"].var().round(2))

# Find the 25th, 50th, 75th percentiles of salaries?
print('25th % :', df["Salary"].quantile(0.25))
print('50th % :', df["Salary"].quantile(0.50))
print('75th % :', df["Salary"].quantile(0.75))

# Calculate the correlation b/w experience and performance?
# * DO their order matter --> No
print("Correlation b/w Experience and Performance")
print(df["Experience"].corr(df["Performance"]).round(2))
print(df["Performance"].corr(df["Experience"]).round(2))

# Find the Range of Salaries?
def find_range(series):
    maximum = series.max()
    minimum = series.min()
    return maximum-minimum
print("Range :", find_range(df["Salary"]))

# Identify the poitential salary outliers using the IQR method?
def outlier_find(series):
    q1,q3 = series.quantile([0.25, 0.75])
    iqr = q3-q1
    lower = q1 - (1.5*iqr)
    upper = q3 + (1.5*iqr)
    return series[(series < lower) | (series > upper)]
print(outlier_find(df["Salary"]))

# Ques : Find the Mode of Performance Scores?
print(df["Performance"].mode())                     # No repetiation is there so all will get entry


print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
import pandas as pd

data = {
    'Student_ID': [101, 102, 103, 104, 105, 106,
                   107, 108, 109, 110, 111, 112],
    'Student': ['Amit', 'Rahul', 'Priya', 'Sneha',
                'Karan', 'Neha', 'Rohan', 'Pooja',
                'Arjun', 'Meera', 'Vikas', 'Anjali'],
    'Branch': ['CSE', 'ECE', 'CSE', 'ECE',
               'MECH', 'CSE', 'MECH', 'ECE',
               'CSE', 'MECH', 'ECE', 'CSE'],
    'Gender': ['Male', 'Male', 'Female', 'Female',
               'Male', 'Female', 'Male', 'Female',
               'Male', 'Female', 'Male', 'Female'],
    'Marks': [85, 75, 92, 80, 68, 95,
              72, 88, 78, 82, 70, 90],
    'Attendance': [90, 80, 98, 85, 70, 95,
                   75, 92, 82, 88, 78, 96],
    'Study_Hours': [4, 3, 6, 4, 2, 7,
                    3, 5, 4, 5, 2, 6]
}

df = pd.DataFrame(data)
# --------------------------------------------------------------------------------------------

# Ques : What is the average marks of each branch?
print(df.groupby("Branch").agg(
    Avg_Mark = ("Marks", "mean")
).reset_index())


# Ques : How many students are there in each branch?
print(df.groupby("Branch").agg(
    Stud_count = ("Student", 'count'),
    Unique_Name = ("Student", 'nunique')
))

# Ques : Which branch studies for the most average hours?
branch_most_study = df.groupby("Branch")["Study_Hours"].mean().sort_values(ascending=False).round(2)
                                                                # Groupby then sorting
print(branch_most_study)
print("Branch with most Study Hours :", branch_most_study.index[0])

# Method 2 :
result = df.groupby("Branch")["Study_Hours"].mean().reset_index()
print(result[result["Study_Hours"] == result["Study_Hours"].max()])

# Ques : Average Marks by Branch and Gender ?
print(df.groupby(["Branch", "Gender"])["Marks"].mean().round(2))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
import pandas as pd

data = {
    'Order_ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'City': ['Mumbai', 'Pune', 'Mumbai', 'Delhi', 'Pune', 'Delhi', 'Mumbai', 'Pune', 'Delhi', 'Mumbai'],
    'Category': ['Electronics', 'Clothing', 'Clothing', 'Electronics', 'Electronics', 'Clothing', 'Electronics', 'Clothing', 'Electronics', 'Clothing'],
    'Sales': [5000, 2000, 1500, 7000, 6000, 2500, 8000, 3000, 4500, 3500],
    'Quantity': [2, 3, 1, 2, 3, 2, 4, 2, 1, 3]
}

df = pd.DataFrame(data)
# --------------------------------------------------------------------------------------------

# Ques : Find total Sales by City?
result = df.groupby("City")["Sales"].sum()
print(result)

# Ques : Find Average Order value by City?
result = df.groupby("City")["Sales"].mean().round(2)
print(result)

# Ques : Find Total Sales by Product Category?
result = df.groupby("Category")["Sales"].sum()
print(result)

# Ques : Find Total Quantity sold by category?
result = df.groupby("Category")["Quantity"].sum()
print(result)

# Ques : Find Sales by City and Category?
result = df.groupby(["City", "Category"])["Sales"].sum()
print(result)

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
data = {
    'Restaurant': ['A', 'B', 'C', 'D', 'E', 'F'],
    'City': ['Pune', 'Mumbai', 'Pune',
             'Mumbai', 'Delhi', 'Delhi'],
    'Rating': [4.2, 4.5, 4.0, 3.8, 4.7, 4.1]
}

df = pd.DataFrame(data)
# --------------------------------------------------------------------------------------------
# Ques : Which city will u prefer to visit for a dinner with gf?
result = df.groupby("City")["Rating"].mean()                # * WHY Mean()?
                                                            # b/c average is most preferred than max in this case
print(result)
print(f"I will prefer {result.index[0]} city")

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
import pandas as pd

data = {
    'Patient_ID': [1, 2, 3, 4, 5, 6, 7],
    'Department': ['Cardiology', 'Neurology', 'Cardiology', 'Orthopedic', 'Neurology', 'Cardiology', 'Orthopedic'],
    'Bill': [5000, 7000, 4000, 3000, 6000, 8000, 3500]
}

df = pd.DataFrame(data)
# --------------------------------------------------------------------------------------------

# Ques : How many patients are there in each department?
result = df.groupby("Department")["Patient_ID"].nunique()
print(result)

