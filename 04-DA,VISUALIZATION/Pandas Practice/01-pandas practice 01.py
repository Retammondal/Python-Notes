import pandas as pd
import numpy as np
import re

print("----------------------1-----------------------")
# ================================================================================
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
# ================================================================================

# Ques : Convert all Names into Title case and remove unnecessary spaces?
df["Name"] = df["Name"].str.strip().str.title()
print(df)

# Ques : Have to clean phone number ?
df["Phone"] = df["Phone"].str.replace(r"[^0-9]", "", regex=True)
                                # Replacing all the other than Number; regex=True need to give
print(df[["Name", "Phone"]])

# Ques : Extract the 6-digit pincode from Address?
df["PinCode"] = df["Address"].str.extract(r"([0-9]{6})")
df["PinCode"] = df["Address"].str.extract(r"(\d{6})")
print(df[["Name", "PinCode"]])

# Ques : Extract those Customers whose Email account is gmail?
# First i will convert email to lower case then check it contain gmail or not
df["Email"] = df["Email"].str.lower()
condition = df["Email"].str.contains("gmail")           # True, False Series
account_with_email = df[condition]
print(account_with_email)

# Ques : Is Nagpur City Present or not in Dataset?
df["City"] = df["Address"].str.extract(r"^([A-Za-z]+),")
print(df[["Name", "City"]])
print("Total Nagpur City:", sum(df["City"].str.contains("Nagpur")))
print("Total Nagpur City:", sum(df["City"].str.contains("nagpur", case=False)))