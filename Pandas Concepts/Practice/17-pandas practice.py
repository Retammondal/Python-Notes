import numpy as np
import pandas as pd

students = pd.DataFrame({
    "Name": ["A", "B", "C", "D", "E"],
    "Maths": [80, np.nan, 70, 90, np.nan],
    "Science": [np.nan, 75, 85, 90, 80],
    "English": [70, 80, np.nan, 95, 85]
})

# Questions :
# Display the dataset.
# Find the missing-value positions.
# Count missing values in each subject.
# Count all missing cells.
# Calculate missing percentages.
# Display only students whose Maths marks are missing.

print(students)
print(students.isnull())
print(students.isnull().sum())
missing_perc = students.isnull().sum().sum() * 100 / students.size
print(missing_perc)
print(students[students["Maths"].isnull()])

# -----------------------------------------------------------------------
import numpy as np
import pandas as pd


df = pd.DataFrame({
    "Student": ["Amit", "Neha", "Ravi", "Priya", "Karan"],
    "Branch": ["CSE", "ECE", "CSE", "ECE", "CSE"],
    "Marks": [90, 85, 80, 95, 85]
})

# Quest : Sort it on base of Branch then break the tie on basis of lower marks first
df_sort = df.sort_values(by=["Branch","Marks"])
print(df_sort)
# Quest : Same but Branch Alphabetically; Marks High to Low within each branch
# Branch alphabetically - ascending, marks high to low - descending
df_sort = df.sort_values(by=["Branch","Marks"], ascending=[True,False])
print(df_sort)

# ================================================================================
data = pd.DataFrame({
    "student": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"],
    "marks":   [88,      95,    91,        95,      84,    91],
    "bonus":   [2,       1,     5,         4,       3,     2]
})

# Question : Least Scoring 3 Students without using nsmallest
# Method 1 :
data_sort = data.sort_values(by="marks")
print(data_sort)
print(data_sort.head(3))

# Method 2 :
data_small = data.nsmallest(3, columns="marks")
print(data_small)

# ================================================================================
employees = pd.DataFrame({
    "Name": ["Amit", "Neha", "Ravi", "Priya", "Karan"],
    "Salary": [50000, 70000, 70000, 60000, 80000],
    "Experience": [2, 3, 5, 4, 2]
})

# Question : Top 3 employees based on salary and experience (First on Salary --> then on Experience)
top_employees = employees.nlargest(3,columns=["Salary","Experience"])
print(top_employees)


# ================================================================================
print("----------------------5---------------------------")
df = pd.DataFrame({
    "Student": ["Amit", "Neha", "Ravi", "Priya", "Karan"],
    "Marks": [85, 95, 75, 90, 80]
})

# Ques : Sort them on basis of marks
df_sort = df.sort_values(by="Marks")
print(df_sort)

# Ques : Dont change the order just give the rank based on Marks
df["Rank"] = df["Marks"].rank()                     # Will give rank ascending (lowest -> highest)
df["Rank"] = df["Marks"].rank(ascending=False)      # Now give (Highest -> Lowest)
print(df)

# ================================================================================
print("----------------------6---------------------------")
df = pd.DataFrame({
    "Student": ["Amit", "Neha", "Ravi", "Priya", "Karan"],
    "Marks": [90, 95, 90, 85, 80]
})

# Ques : Perform Ranking on this data where Marks are same?
df["Avg Rank"] = df["Marks"].rank()
# Method Average (Default) => if rank is coming 2,3 --> asign both 2.5

df["Min Rank"] = df["Marks"].rank(method='min')
# Method Min => min position will given to all + skip the rest position

df["Max Rank"] = df["Marks"].rank(method='max')
# Method Max => max position will given to all + skip the rest position

df["First Rank"] = df["Marks"].rank(method='first')
# Method First => If tied gives rank based on First Appearance

df["Dense Rank"] = df["Marks"].rank(method="dense")
# Method Dense => Assign both same rank + start next rank from next
print(df)



# ================================================================================
print("----------------------7---------------------------")
data = {
    "Product": [
        "Laptop", "Phone", "Tablet", "Mouse", "Keyboard",
        "Monitor", "Laptop", "Phone", "Mouse", "Monitor",
    ],
    "Category": [
        "Electronics", "Electronics", "Electronics", "Accessories", "Accessories",
        "Electronics", "Electronics", "Electronics", "Accessories", "Electronics",
    ],
    "Salesperson": [
        "Amit", "Neha", "Ravi", "Amit", "Neha",
        "Ravi", "Neha", "Amit", "Ravi", "Neha",
    ],
    "MRP": [
        80000, 50000, 30000, 5000, 7000,
        45000, 90000, 60000, 8000, 45000,
    ],
    "Units_Sold": [
        4, 5, 3, 10, 7,
        3, 5, 6, 12, 4,
    ],
}

df = pd.DataFrame(data)
print(df)

# Ques : Which products has the highest price? show top 3
df_top3 = df.nlargest(3, columns="MRP")
print(df_top3)

# Ques : Which products has the lowest price? show top 5(Without nsmallest)
df_below3 = df.sort_values(by="MRP").head(5)
print(df_below3)

# Ques : Find top 3 sale transactions?
df["Sales"] = df["MRP"] * df["Units_Sold"]
df_top3_Sales = df.nlargest(3, columns="Sales")
print(df)
print(df_top3_Sales)

# Ques : Sort by category and revenue/sales --> category : asc, rev : desc
df_sorted = df.sort_values(
    by=["Category", "Sales"], 
    ascending=[True, False]
)
print(df_sorted)

# ================================================================================
print("----------------------8---------------------------")
data = {
    "Employee_ID": [101, 102, 101,101],
    "Name": ["Rahul", "Priya", "Rahul", "Rahul"],
    "Salary": [40000, 50000, 45000, 45000]
}
data = pd.DataFrame(data)
print(data)

# Ques : % of Duplicate Rows?
total_duplicates = data.duplicated(keep=False).sum()                # Why Keep=False?
duplicate_perc = total_duplicates * 100/len(data)                   # We need all Ocurrances..
print("Duplicate %", duplicate_perc)

# Ques : How much % of IDs are duplicate?
total_duplicate_ids = data.duplicated(subset=["Employee_ID"], keep=False).sum()
duplicate_perc = total_duplicate_ids * 100/len(data)
print("Duplicate % ID", duplicate_perc)

# Ques : Give the updated DataFrame with removing all the Duplicates ID (But keep the last one)?
clean_df = data.drop_duplicates(subset=["Employee_ID"], keep='last')
print(clean_df)


# ================================================================================
print("----------------------9---------------------------")
import pandas as pd

df = pd.DataFrame({
    "Customer_ID": [1, 2, 3, 1, 4, 5, 6, 2, 7, 8],
    "Name": [" Rahul", "PRIYA ", "amit  ", "Rahul", " SNEHA", "karan", "NEHA", "Priya  ", "rohan", "POOJA"],
    "Gender": ["Male", "FEMALE", "male", "Male", "Female", "MALE", "female", "FEMALE", "Male", "female"],
    "City": ["Nagpur", "MUMBAI", "NGP", "Nagpur", "PUNE", "nagpur", "MUM", "Mumbai", "Pune", "NGP"],
    "Purchase_Amount": [500, 700, 300, 500, 900, 450, 600, 700, 800, 350]
})

print(df)

# Ques : Display the first 5 Records ?
print(df.head(5))

# Ques : Identify completely duplicated row & Remove that Duplicate last occurances?
duplicated_df_boolean = df.duplicated()

print(df[duplicated_df_boolean])                # Will give the Duplicate Row Details
print(df[~duplicated_df_boolean])               # Method 1 : Remove all the Duplicates
print(df.drop_duplicates())                     # MEthod 2 : Remove all the Duplicates

# Ques : Identify Repeated customer ID Values ?
print(df["Customer_ID"][df.duplicated(subset=["Customer_ID"])])
print(df[df.duplicated(subset=["Customer_ID"])])

# Ques : Remove unnecessary spaces from name,gender,City and convert names to title case,small case, capital case?
# IN Name there can be unnecessary space in front/back/middle
df["Name"] = df["Name"].str.strip().str.replace(r"\s+", " ").str.capitalize()
df["Gender"] = df["Gender"].str.strip().str.lower()
df["City"] = df["City"].str.strip().str.upper()

# Ques : Replace NGP with Nagpur and MUM with Mumbai
df["City"] = df["City"].str.replace({                       # * .str.replace --> to replace multiple give in Dictionary
    "NGP" : "NAGPUR", 
    "MUM" : "MUMBAI"
    })
print(df)

# Ques : Find Unique Cities
print(df["City"].drop_duplicates())
print(df["City"].unique())

# ================================================================================
print("----------------------10---------------------------")
import pandas as pd
data = {
    'Customer_ID': [101, 102, 103, 104, 105],

    'Name': [
        'aditya jain',
        'PRIYA SHARMA',
        'Rahul Verma',
        'sneha patil',
        'AMIT KUMAR'
    ],

    'City': [
        'nagpur',
        'MUMBAI',
        'Pune',
        'NAGPUR',
        'mumbai'
    ],

    'Email': [
        'ADITYA@GMAIL.COM',
        'priya@yahoo.com',
        'RAHUL@GMAIL.COM',
        'sneha@gmail.com',
        'amit@outlook.com'
    ]
}
df = pd.DataFrame(data)
print(df)

# Ques : Convert all names to Upper Case ?
df["Name"] = df["Name"].str.upper()

# Convert City to Title case and Email to Lower case?
df["City"] = df["City"].str.title()
df["Email"] = df["Email"].str.lower()

# * NOTE : 
# * .lower() and .upper() only affect alphabetic characters.
# * Digits (0-9) and symbols (@, #, $, %, etc.) remain unchanged.

# ================================================================================
print("----------------------11---------------------------")

data = {
    'Name': ['   Aditya   ', '   Priya', 'Rahul   ']
}
df = pd.DataFrame(data)

# Ques : Add 3 column in that 
# 1st : remove left irrelevant spaces
# 2nd : remove right irrelevant spaces
# 3rd : remove both side
df["Left"] = df["Name"].str.lstrip()
df["Right"] = df["Name"].str.rstrip()
df["Both"] = df["Name"].str.strip()
print(df)

# ================================================================================
print("----------------------12---------------------------")
data = {
    'Email': [
            ' ADITYA@GMAIL.COM ',
            ' PRIYA@YAHOO.COM ',
            'RAHUL@OUTLOOK.COM'
        ]
}
df = pd.DataFrame(data)

# Ques : Format Email(Without spaces); Username; Domain(gmail,yahoo) -- > add these columns
df["Email"] = df["Email"].str.strip().str.lower()
df["username"] = df["Email"].str.split("@").str[0]
                                                    # * Beutiful concept of str.split().str[index]
df["email"] = df["Email"].str.split("@").str[1].str.split(".").str[0]                                                                                             
print(df)

# ================================================================================
print("----------------------13---------------------------")
data = {
    'Customer_ID': [101, 102, 103, 104, 105],
    'Email': [
        'aditya@gmail.com',
        'priya@yahoo.com',
        'rahul@outlook.com',
        'sneha@gmail.com',
        'amit@hotmail.com'
    ]
}
df = pd.DataFrame(data)

# Ques : Show the Gmail Users?
condition = (df["Email"].str.split("@").str[1] == "gmail.com")
gmail_customers = df[condition]
print(gmail_customers)