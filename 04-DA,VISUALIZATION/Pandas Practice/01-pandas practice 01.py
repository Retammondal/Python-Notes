import pandas as pd
import numpy as np
import re

# ==================================================
# REAL-WORLD DATA CLEANING & REGEX PRACTICE
# ==================================================
# 1. SETUP MESSY CUSTOMER DATASET

data = {
    'Customer_ID': [101, 102, 103, 104, 105, 106, 107, 108],

    'Name': [
        '  ADITYA JAIN  ',
        'priya sharma',
        'RAHUL VERMA',
        ' Sneha Patil',
        'AMIT KUMAR ',
        'neha deshmukh',
        None,
        '  ROHIT SHAH '
    ],

    'Email': [
        'ADITYA@GMAIL.COM',
        'priya@yahoo.com',
        'RAHUL@GMAIL.COM',
        'sneha@outlook.com',
        None,
        'NEHA@GMAIL.COM',
        'rohit@yahoo.com',
        'amit@gmail.com'
    ],

    'Phone': [
        '98765-43-ef210',
        '91234 56780',
        '998dw8776655',
        '87654_32109',
        '9876543210',
        None,
        '8877665544',
        '7766554433'
    ],

    'Address': [
        'Nagpur, Maharashtra 440001',
        'Mumbai, Maharashtra 400053',
        'Pune, Maharashtra 411038',
        'Nagpur, Maharashtra 440010',
        'Delhi, Delhi 110001',
        'Mumbai, Maharashtra 400001',
        'Pune, Maharashtra 411045',
        'Nagpur, Maharashtra 44002'
    ],

    'Customer_Type': [
        'regular',
        'PREMIUM',
        'Regular',
        'premium',
        'REGULAR',
        'Premium',
        'regular',
        'PREMIUM'
    ]
}

df = pd.DataFrame(data)
print(df)


# --------------------------------------------------
# 2. CLEANING NAMES & PHONE NUMBERS

# Ques : Convert all Names into Title case and remove unnecessary spaces?
df["Name"] = df["Name"].str.strip().str.title()
print(df)                                               # Strips outer whitespace and capitalizes each word

# Ques : Have to clean phone number ?
df["Phone"] = df["Phone"].str.replace(r"[^0-9]", "", regex=True)
                                                        # Replacing all characters other than Numbers (`[^0-9]`)
                                                        # with empty string ""; regex=True is required.
print(df[["Name", "Phone"]])


# --------------------------------------------------
# 3. EXTRACTING PINCODE & FILTERING BY EMAIL DOMAIN

# Ques : Extract the 6-digit pincode from Address?
df["PinCode"] = df["Address"].str.extract(r"([0-9]{6})")
df["PinCode"] = df["Address"].str.extract(r"(\d{6})")
                                                        # Both patterns match strictly 6 digits; row with
                                                        # 5-digit '44002' returns NaN.
print(df[["Name", "PinCode"]])

# Ques : Extract those Customers whose Email account is gmail?
# First convert email to lower case, then check if it contains "gmail"
df["Email"] = df["Email"].str.lower()
condition = df["Email"].str.contains("gmail")
                                                        # Returns True/False Series (Note: pass na=False
                                                        # if None/NaN values exist when masking!)
account_with_email = df[condition]
print(account_with_email)


# --------------------------------------------------
# 4. EXTRACTING CITY & CASE-INSENSITIVE MATCHING

# Ques : Is Nagpur City Present or not in Dataset?
df["City"] = df["Address"].str.extract(r"^([A-Za-z]+),")
                                                        # Extracts letters from start of string (^) up to `,`
print(df[["Name", "City"]])

print("Total Nagpur City:", sum(df["City"].str.contains("Nagpur")))
                                                        # Case-sensitive search for "Nagpur"

print("Total Nagpur City:", sum(df["City"].str.contains("nagpur", case=False)))
                                                        # case=False ignores uppercase/lowercase differences

