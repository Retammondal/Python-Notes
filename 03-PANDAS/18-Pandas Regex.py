import pandas as pd
import re

# ==================================================
# PANDAS: REGULAR EXPRESSIONS (REGEX) WITH .str ACCESSOR
# ==================================================
# 1. REGEX SYMBOLS & QUANTIFIERS CHEAT SHEET
# Always use raw strings `r"..."` in Python so backslashes (`\d`, `\s`, `\w`)
# are passed directly to the regex engine instead of being treated as escapes.
#
# | Regex Symbol | Meaning                               | Example       |
# |--------------|---------------------------------------|---------------|
# | \d           | Any digit from 0 to 9                 | \d            |
# | \d+          | One or more digits                    | 12345         |
# | \d{6}        | Exactly six digits                    | 440001        |
# | \d{10}       | Exactly ten digits                    | 9876543210    |
# | [A-Z]        | Any uppercase letter                  | A, B, C       |
# | [a-z]        | Any lowercase letter                  | a, b, c       |
# | [0-9]        | Any digit                             | 0, 1, 2       |
# | [A-Z]{3}     | Exactly three uppercase letters       | ABC           |
# | [A-Za-z]+    | One or more upper/lowercase letters   | Amit, Priya   |
# | [^@]         | Negated set: any char EXCEPT `@`      | aditya        |
# | \w           | Word char (letter, digit, underscore) | user_1        |
# | \s           | Any whitespace (space, tab, newline)  | " ", \t, \n   |
# | .            | Any single character (except \n)      | a, 1, @       |
# | \.           | Literal dot (escaped with \)          | .com, .in     |
# | +            | One or more occurrences               | \d+           |
# | *            | Zero or more occurrences              | A*            |
# | ?            | Zero or one occurrence (optional)     | colou?r       |
# | ^            | Beginning of text                     | ^ABC          |
# | $            | End of text                           | 123$          |
# | (...)        | Capture group (extracted via extract) | (\d{6})       |


# =======================================================================
# HOW str.extract() WORKS & COMMON MISTAKES
# =======================================================================
# - Used to extract text matching a regex pattern from a string column.
# - Requires at least one capturing group `(...)`.
# - Returns the FIRST match found per row; if no match exists, returns NaN.
# - One `(...)` -> returns 1 column | Multiple `(...)` -> returns multiple columns.
#
# Syntax : df["new_col"] = df["col"].str.extract(r"(pattern)")

info_df = pd.DataFrame({
    "info": [
        "Amit-25", 
        "Priya-30", 
        "Rahul-28"
    ]})

# Quest : Extract letters only, numbers only, and both together?
info_df["Name"] = info_df["info"].str.extract(r"([A-Za-z]+)")
                               # [A-Za-z] = upper/lower letters; + = 1 or more

info_df["Age"] = info_df["info"].str.extract(r"(\d+)")
                               # \d = digit (0-9); + = 1 or more digits

info_df[["name_grp", "age_grp"]] = info_df["info"].str.extract(r"([A-Za-z]+)-(\d+)")
                               # Multiple groups: 1st () -> name_grp, 2nd () -> age_grp
print(info_df)

# Common Mistake: Forgetting capturing parentheses `()`
# info_df["err"] = info_df["info"].str.extract(r"\d+")
                               # ❌ ERROR: ValueError: pattern contains no capture groups
                               # ✅ FIX: Wrap the pattern in parentheses -> r"(\d+)"


# --------------------------------------------------
# 3. PRACTICE 1: 

addr_df = pd.DataFrame({
    'Address': [
        'Civil Lines, Nagpur, Maharashtra 440001',
        'Andheri, Mumbai, Maharashtra 400053',
        'Kothrud, Pune, Maharashtra 411038',
        'Dharampeth, Nagpur, Maharashtra 440010'
    ]
})

# Quest : Extract Pin Code for every address?
addr_df["PinCode"] = addr_df["Address"].str.extract(r"(\d{6})")
                               # Pin code is strictly 6 digits
print(addr_df)


# --------------------------------------------------
# 4. PRACTICE 2: EXTRACTING ALPHANUMERIC EMPLOYEE CODES

emp_df = pd.DataFrame({
    'Employee_Info': [
        'Employee EMP101 belongs to IT',
        'Employee HR202 belongs to HR',
        'Employee FN303 belongs to Finance',
        'Employee EMP404 belongs to IT'
    ]
})

# Quest : Create a New Column for Employee Code? (By two Views)
emp_df["Emp_Code"] = emp_df["Employee_Info"].str.extract(r"([A-Z]+\d{3})")
                               # Continuous uppercase A-Z followed by 3 digits

emp_df["Emp_Code"] = emp_df["Employee_Info"].str.extract(r"([A-Z]{2,3}\d+)")
                               # 2 to 3 uppercase letters followed by 1+ digits
print(emp_df)


# --------------------------------------------------
# 5. PRACTICE 3: EXTRACTING USERNAME & DOMAIN FROM EMAIL

email_df = pd.DataFrame({
    'Email': [
        'aditya@gmail.com',
        'priya@yahoo.com',
        'rahul@outlook.com',
        'sneha@gmail.com'
    ]
})

# Quest : Find the UserName before `@` using Regex?
email_df["UserName"] = email_df["Email"].str.extract(r"^([^@]+)@")
                               # ^     -> Start of string
                               # [^@]  -> Anything except @
                               # +     -> One or more times
                               # (...) -> Capture group returned by extract()
                               # @     -> Literal @ character

# Quest : Extract Full Domain and Domain Provider Name using Regex?
email_df["Full_Domain"] = email_df["Email"].str.extract(r"@(.+)$")
                               # @ matches literal @; (.+)$ captures everything
                               # after @ until end of string ($) -> gmail.com

email_df["Domain_Only"] = email_df["Email"].str.extract(r"@([A-Za-z]+)\.")
                               # Captures letters between `@` and literal dot `\.`
                               # -> gmail
print(email_df)


# --------------------------------------------------
# 6. PRACTICE 4: MULTI-COLUMN EXTRACTION (NORMAL VS MENTOS METHOD)

prod_df = pd.DataFrame({
    'Product_Code': [
        'ELC-101-IND',
        'FUR-205-USA',
        'CLO-301-IND',
        'ELC-402-UK'
    ]
})

# Quest : Split Product_Code into 3 columns: category_code, product_num, country_code?

# Normal Method: 3 separate extract() calls
prod_df["category_code"] = prod_df["Product_Code"].str.extract(r"^([A-Z]+)-")
prod_df["product_num"] = prod_df["Product_Code"].str.extract(r"-([0-9]+)-")
prod_df["country_code"] = prod_df["Product_Code"].str.extract(r"-([A-Z]+)$")
print(prod_df)

# Mentos Method: Single extract() with multiple capture groups
prod_df[['category_code', 'product_num', 'country_code']] = (
    prod_df["Product_Code"].str.extract(
        r"([A-Z]{3})-(\d+)-([A-Z]{2,3})"
    )                          # Retreives all 3 matching patterns in one pass
)                              # and unpacks directly into 3 columns
print(prod_df)


# =======================================================================
# ALL 9 PANDAS REGEX METHODS IN ACTION
# =======================================================================

sample = pd.Series([
    "Order #101 placed on 2026-05-12",
    "Order #202 placed on 2026-06-18",
    "Invalid log entry 999",
    "Order #303 & #404 placed on 2026-07-01"
])

print("1. contains:\n", sample.str.contains(r"^Order", regex=True))
                               # 1. str.contains() -> Check if pattern exists
                               #    (returns True/False boolean mask)

print("\n2. extract:\n", sample.str.extract(r"#(\d+)"))
                               # 2. str.extract() -> Extract FIRST capture group
                               #    match into columns

print("\n3. extractall:\n", sample.str.extractall(r"#(\d+)"))
                               # 3. str.extractall() -> Extract ALL capture group
                               #    matches (returns MultiIndex DataFrame)

print("\n4. replace:\n", sample.str.replace(r"#\d+", "#XXX", regex=True))
                               # 4. str.replace() -> Regex find & replace

print("\n5. match:\n", sample.str.match(r"Order #\d+"))
                               # 5. str.match() -> Match pattern strictly from
                               #    the BEGINNING of string

codes = pd.Series(["EMP101", "EMP101_extra", "HR202"])
print("\n6. fullmatch:\n", codes.str.fullmatch(r"[A-Z]{2,3}\d{3}"))
                               # 6. str.fullmatch() -> ENTIRE string must satisfy
                               #    the pattern completely

print("\n7. findall:\n", sample.str.findall(r"#\d+"))
                               # 7. str.findall() -> Return a list of ALL
                               #    non-overlapping matches per row

messy = pd.Series(["Amit - 9876543210", "Priya:9123456780", "Rahul | 9988776655"])
print("\n8. split:\n", messy.str.split(r"\s*[-:|]\s*", expand=True))
                               # 8. str.split() -> Split string using a regex
                               #    delimiter (expand=True returns DataFrame)

print("\n9. count:\n", sample.str.count(r"#\d+"))
                               # 9. str.count() -> Count how many times the
                               #    regex pattern occurs in each row