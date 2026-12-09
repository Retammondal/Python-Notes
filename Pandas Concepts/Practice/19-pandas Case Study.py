import pandas as pd
import numpy as np

data = {
    'Employee_ID': [201, 202, 203, 204, 205, 206,
                    207, 208, 209, 210, 211, 201],

    'Employee_Name': ['Amit', 'Priya', 'Rahul', 'Sneha',
                      'Karan', 'Neha', 'Rohit', 'Anjali',
                      'Vikas', 'Pooja', 'Arjun', 'Amit'],

    'Department': ['IT', 'HR', 'it', 'Finance', 'HR',
                   'IT', 'Finance', 'hr', 'IT', 'Finance',
                   'HR', 'IT'],

    'Salary': ['50000', '45000', '60000', 'invalid',
               '40000', '70000', '55000', '48000',
               '65000', '52000', '42000', '50000'],

    'Attendance': [95, 90, np.nan, 85, 88, 92,
                   75, np.nan, 96, 80, 89, 95],

    'Experience': [2, 4, 6, 1, 3, 8,
                   5, 2, 7, 4, 1, 2],

    'Performance_Rating': [4, 5, 4, 3, np.nan, 5,
                           3, 4, 5, np.nan, 3, 4]
}

df = pd.DataFrame(data)

# First We should check all DataTypes 
print(df.dtypes)