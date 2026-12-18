import pandas as pd
import numpy as np

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan',
                'Neha', 'Rohit', 'Anjali', 'Vikas', 'Pooja'],
    'Maths': [45, 67, 78, 89, 56, 90, 72, 65, 81, 77],
    'Science': [55, 72, 80, 85, 60, 95, 75, 68, 83, 79],
    'English': [60, 70, 75, 90, 65, 88, 78, 72, 80, 82]
}

df = pd.DataFrame(data)

df
# Ques : Find All Students Maths Marks average...
print(df["Maths"].mean())

# Ques : FInd all Students Average Marks
print(df[["Maths", "Science", 'English']].mean(axis=0))
df["Avg_Marks"] = df[["Maths", "Science", 'English']].mean(axis=1)
print(df)

# We can use numeric_only=True; by taking by default all the columns where only numeric values are present
print(df.mean(numeric_only= True))                  # df[["Maths", "Science", 'English']].mean(axis=0)
df["AVG_MARKS"] = df.mean(numeric_only=True,axis=1)

# Want max marks for each student?
df["Max_marks"] = df.max(numeric_only=True,axis=1)
print(df)

# Want max marks along each Subject
print(df.max(numeric_only=True))            # Problem is this will also includ max, avg 😅
print(df[["Maths", "Science", "English"]].max())

# Find the Student with the Highest Maths Marks?
highest_Math_Mark = df["Maths"].max()
top_student = df[df["Maths"] == highest_Math_Mark]
print(top_student[["Student", "Maths"]])




# Prove that Median is not affected by outliers but mean is..
marks = pd.Series([10,20,30,40,50])
mean1 = marks.mean()
median1 = marks.median()
marks = pd.Series([10,20,30,40,50,5000])
mean2 = marks.mean()
median2 = marks.median()
print(mean1,median1)
print(mean2,median2)

marks = pd.Series([10,20,30,20,40,20,50])
# Find the most frequent marks
print(marks.mode())             # mode always gives the most frequent occuring value

employees = pd.DataFrame({
    'Name': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan', 'Neha'],
    'Department': [
        'IT', 'HR', 'IT', 'Finance', 'IT', 'HR'
    ]
})
# How to figure out from whice department there is most number of employees?
print(employees['Department'].mode())

class_a = pd.Series([48, 49, 50, 51, 52])

class_b = pd.Series([20, 35, 50, 65, 80])

# which class has more standard deviation?
print(class_a.std())
print(class_b.std())