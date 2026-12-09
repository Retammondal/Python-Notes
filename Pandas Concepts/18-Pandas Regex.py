import pandas as pd
import re

# ==============================================================================
# PANDAS: REGULAR EXPRESSIONS (REGEX) WITH .str ACCESSOR
# ==============================================================================
# 1. REGEX SYMBOLS & QUANTIFIERS CHEAT SHEET
# Always use raw strings `r"..."` in Python so backslashes (`\d`, `\s`, `\w`)
# are passed directly to the regex engine instead of being treated as escapes.
#
# +-------------+--------------------------------------+-----------------------+
# | Regex Symbol| Meaning                              | Example               |
# +-------------+--------------------------------------+-----------------------+
# | \d          | Any digit from 0 to 9                | \d                    |
# | \d+         | One or more digits                   | 12345                 |
# | \d{6}       | Exactly six digits                   | 440001                |
# | \d{10}      | Exactly ten digits                   | 9876543210            |
# | [A-Z]       | Any uppercase letter                 | A, B, C               |
# | [a-z]       | Any lowercase letter                 | a, b, c               |
# | [0-9]       | Any digit                            | 0, 1, 2               |
# | [A-Z]{3}    | Exactly three uppercase letters      | ABC                   |
# | [A-Za-z]+   | One or more upper/lowercase letters  | Amit, Priya           |
# | .           | Any single character (except \n)     | a, 1, @               |
# | \.          | Literal dot (escaped with \)         | .com, .in             |
# | +           | One or more occurrences              | \d+                   |
# | *           | Zero or more occurrences             | A*                    |
# | ^           | Beginning of text                    | ^ABC                  |
# | $           | End of text                          | 123$                  |
# | (...)       | Capture group (required for extract) | (\d{6})               |
# +-------------+--------------------------------------+-----------------------+

string = "Hellow Retam, You are 124 and 345 and 34567"
print(string.findall(r"(\d)"))




print("-----------------------1------------------------")
# 2. EXTRACTING NAME & 10-DIGIT MOBILE NUMBER
data = {
    'Customer_Info': [
        'Amit - 9876543210',
        'Priya - 9123456780',
        'Rahul - 9988776655',
        'Sneha - 8765432109'
    ]
}
df = pd.DataFrame(data)

# ----------------------------------------------------------
# Quest : Give the Name and Mobile Number column separately?
df["Name"] = df["Customer_Info"].str.extract(r"([A-Za-z]+)")
df["Mobile"] = df["Customer_Info"].str.extract(r"(\d{10})")   # Mobile is strictly 10 digits
print(df)


print("-----------------------2------------------------")
# 3. EXTRACTING 6-DIGIT PIN CODE FROM ADDRESS
data = {
    'Address': [
        'Civil Lines, Nagpur, Maharashtra 440001',
        'Andheri, Mumbai, Maharashtra 400053',
        'Kothrud, Pune, Maharashtra 411038',
        'Dharampeth, Nagpur, Maharashtra 440010'
    ]
}
df = pd.DataFrame(data)

# ----------------------------------------------------------
# Quest : Extract Pin Code for every address?
df["PinCode"] = df["Address"].str.extract(r"(\d{6})")         # Pin code is strictly 6 digits
print(df)


print("-----------------------3------------------------")
# 4. EXTRACTING ALPHANUMERIC EMPLOYEE CODES
data = {
    'Employee_Info': [
        'Employee EMP101 belongs to IT',
        'Employee HR202 belongs to HR',
        'Employee FN303 belongs to Finance',
        'Employee EMP404 belongs to IT'
    ]
}
df = pd.DataFrame(data)

# ----------------------------------------------------------
# Quest : Create a New Column for Employee Code?
df["Emp_Code"] = df["Employee_Info"].str.extract(r"([A-Z]+\d{3})")     # Continuous A-Z & 3 digits
df["Emp_Code"] = df["Employee_Info"].str.extract(r"([A-Z]{2,3}\d+)")   # 2 or 3 A-Z & 1+ digits
print(df)


print("-----------------------4------------------------")
# 5. EXTRACTING DOMAIN NAME FROM EMAIL
data = {
    'Email': [
        'aditya@gmail.com',
        'priya@yahoo.com',
        'rahul@outlook.com',
        'sneha@gmail.com'
    ]
}
df = pd.DataFrame(data)

# ----------------------------------------------------------
# Quest : Extract Domain name using regex?
# `@` matches literal @, `(...)` captures everything after @ until end of string
df["Full_Domain"] = df["Email"].str.extract(r"@([A-Za-z0-9.-]+)")     # e.g., gmail.com
df["Domain_Only"] = df["Email"].str.extract(r"@([A-Za-z]+)\.")        # e.g., gmail (before dot)
print(df)


print("-----------------------5------------------------")
# 6. ALL 9 PANDAS REGEX METHODS IN ACTION
sample = pd.Series([
    "Order #101 placed on 2026-05-12",
    "Order #202 placed on 2026-06-18",
    "Invalid log entry 999",
    "Order #303 & #404 placed on 2026-07-01"
])

# 1. str.contains()  -> Check if pattern exists (returns True/False mask)
print("1. contains('Order'):\n", sample.str.contains(r"^Order", regex=True))

# 2. str.extract()   -> Extract FIRST capture group match into columns
print("\n2. extract(r'#(\\d+)'):\n", sample.str.extract(r"#(\d+)"))

# 3. str.extractall()-> Extract ALL capture group matches (returns MultiIndex DataFrame)
print("\n3. extractall(r'#(\\d+)'):\n", sample.str.extractall(r"#(\d+)"))

# 4. str.replace()   -> Regex find & replace
print("\n4. replace(r'#\\d+', '#XXX'):\n", sample.str.replace(r"#\d+", "#XXX", regex=True))

# 5. str.match()     -> Match pattern strictly from the BEGINNING of string
print("\n5. match(r'Order #\\d+'):\n", sample.str.match(r"Order #\d+"))

# 6. str.fullmatch() -> ENTIRE string must satisfy the pattern completely
codes = pd.Series(["EMP101", "EMP101_extra", "HR202"])
print("\n6. fullmatch(r'[A-Z]{2,3}\\d{3}'):\n", codes.str.fullmatch(r"[A-Z]{2,3}\d{3}"))

# 7. str.findall()   -> Return a list of ALL non-overlapping matches per row
print("\n7. findall(r'#\\d+'):\n", sample.str.findall(r"#\d+"))

# 8. str.split()     -> Split string using a regex delimiter
messy = pd.Series(["Amit - 9876543210", "Priya:9123456780", "Rahul | 9988776655"])
print("\n8. split(r'\\s*[-:|]\\s*'):\n", messy.str.split(r"\s*[-:|]\s*", expand=True))

# 9. str.count()     -> Count how many times the regex pattern occurs in each row
print("\n9. count(r'#\\d+'):\n", sample.str.count(r"#\d+"))


