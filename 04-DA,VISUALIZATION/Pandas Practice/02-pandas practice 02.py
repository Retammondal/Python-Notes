import numpy as np
import pandas as pd

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan'],
    'Attendance': [90, 95, 60, 80, 70],
    'Marks': [900, 950, 600, 800, 700]
}

df = pd.DataFrame(data)

# Suppose a college wants to identify students who qualify for placement training.
# Rules:
# - Marks must be at least 600.
# - Attendance must be at least 75%.
# Both conditions must be satisfied.

marks_condition = df['Marks'] > 600
attendance_condition = df["Attendance"] > 75
final_list = df[marks_condition & attendance_condition]
print(final_list)

# Quest : Create a new column Placement_training --> eligible , Not eligible
df["Placement_Training"] = np.where(marks_condition & attendance_condition, "Eligible", "Not Eligible")
print(df)

# Quest : Update marks with + 5
df["Updated_marks"] = df["Marks"] + 5

# Quest : Update marks with + 10 (But with Function)
def calculate_bonus(marks):
    return marks+10
df["Updated_marks2"] = df["Marks"].apply(calculate_bonus)
print(df)

# Quest : Based on the Attendence Give Verdict Column ?
# 85 or above : Excellent
# > 70 : Good
# Drop
# Method 1 : np.where
# Method 2 : np.select
# Method 3 : .apply()
def verdict(attendance):
    if attendance >= 85:
        return "Excellent"
    elif attendance > 70:
        return "Good"
    else:
        return "Drop"
df["Verdict"] = df["Attendance"].apply(verdict)
print(df)