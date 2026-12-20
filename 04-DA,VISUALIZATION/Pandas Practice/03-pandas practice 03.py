import pandas as pd
import numpy as np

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