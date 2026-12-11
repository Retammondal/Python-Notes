
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1001],
    "Customer_Name": ["Amit", "Priya", "Rahul", "Sneha", "Karan", "Neha", "Rohit", "Anjali", "Vikas", "Pooja", "Arjun", "Amit"],
    "Product": ["Laptop", "Mobile", "Headphones", "Tablet", "Laptop", "Mouse", "Keyboard", "Mobile", "Monitor", "Tablet", "Headphones", "Laptop"],
    "Category": ["Electronics", "electronics", "Accessories", "Electronics", "Electronics", "accessories", "Accessories", "Electronics", "electronics", "Electronics", "Accessories", "Electronics"],
    "Quantity": [1, 2, 1, "two", 1, 3, 2, 1, 1, 2, 1, 1],
    "Price": [55000, 20000, 1500, 18000, 52000, 500, 1200, 22000, 15000, 17000, 1800, 55000],
    "Order_Status": ["Delivered", "delivered", "Pending", "CANCELLED", "Delivered", "pending", "Delivered", "Shipped", "delivered", "Pending", "Delivered", "Delivered"],
    "Rating": ["5.0", "4.0", "nan", "3.0", "5.0", "4.0", "3.0", "nan", "4.0", "5.0", "2.0", "5.0"]
})

print(df)

# First some thing I need to do to attemp all questions correctly...
# 1. Remove the Duplicates based on Order ID
# 2. Category and OrderStatus make it capitalize

df["Category"] = df["Category"].str.capitalize()
df["Order_Status"] = df["Order_Status"].str.capitalize()
df = df.drop_duplicates(subset=["Order_ID"])
print(df)

# Ques : Display only OrderID, Product and Price
print(df[["Order_ID", "Product", "Price"]])

# Ques : Find Orders where Price > 20000
condition = df["Price"] > 20000
print(df[["Order_ID", "Price"]][condition])

# Ques : Find Orders belonging to Electronics
print(df[["Order_ID", "Product", "Category"]][df["Category"]=="Electronics"])

# Ques : Find Delivered ordered having a rating of at least 4.
print(df[
    (df["Order_Status"]=="Delivered") & 
    (df["Rating"]>"4.0")                    # * NOTE : 
                                            # Here Quantity is in String Format...So to compare we can't use int
                                            # But if we use str format this will do exactly similar like comparison
                                            # "4.5" > "4.0"     -- True
                                            # * HEre also can't compare "4" with "4.5"
    ])


# Ques : Check the Current Data Types?
print(df.dtypes)                        # Will list out all Columns DataTypes(Str/int/Object/float)

# Ques : Find Orders with Quantity > 1?
# print(df[df["Quantity"]>"1"])             # * NOTE :
                                            # We can't compare untill all are valid
                                            # IF all are integer but in string format then it would work
                                            # But it has 'two' which can't be compare with '2' --> ERROR

# Convert Quantity into Numeric Format ?
df['Quantity'] = pd.to_numeric(df["Quantity"],errors='coerce')

# Convert Rating into Numeric Data?
df["Rating"] = pd.to_numeric(df["Rating"],errors='coerce')

# Identify the records where Quantity can't be converted?
# * NOTE : after pd.to_numeric(errors=coerce) all not convertable data will be NaN
quantity_isna = df["Quantity"].isna()
quantity_isna_record = df[quantity_isna]
print(quantity_isna_record)

# Ques : Count Missing Ratings ?
missing_ratings_count = df["Rating"].isna().sum()
print(missing_ratings_count)

# Ques : Calculate the % of missing ratings?
total = len(df)
per_missing = (missing_ratings_count*100/total)
per_missing = (df["Rating"].isna().mean() * 100)                # ? How this giving % of missing ?
                                                                # mean = sum / count
                                                                # df["Rating"].isna() => [False True False ....]
                                                                # df["Rating"].isna().mean == [..].sum() / [..].count()
                                                                # * Shortcut of Missing and Non Missing % ?
                                                                # Series.isna().mean() * 100 ==> % of Missing
                                                                # Series.notna().mean() * 100 ==> % of Non-Missing
print(per_missing)

# Ques : Replace Missing ratings with Median Rating ?
median_rating = df["Rating"].median()                       # * Series.median() by default skips N/A
                                                            # .median(skipna=False) to not skip
df["Rating"] = df["Rating"].fillna(median_rating)           # * Series.fillna(value) -- fill the value in place of n/a

# Ques : Replace Quantity with median Quantity?
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())

print(df)

# Ques : Display Unique Category Values?
print(df["Category"].unique())              # Gives in form of Array
print(df["Category"].nunique())              # Gives no of Unique

# Ques : Count Orders under Each Status?
print(df["Order_Status"].value_counts())

# Ques : Give % of Orders under Each Status?
print(round(df["Order_Status"].value_counts(normalize=True)*100),2)

# Ques : Create a Total_Amount column using qtyXprice
df["Total_Amount"] = df["Quantity"] * df["Price"]
print(df)

# Ques : Classify Order as High value if Total Amount >30000 otherwise Regular ?
df["Order_Type"] = np.where(
    df["Total_Amount"] >= 30000, "High Value", "Regular"
)
print(df)

# Ques : Rename Customer Name to Customer; Total_Amount to Order_Value?
df = df.rename(columns={
    "Customer_Name" : "Customer",
    "Total_Amount" : "Order_Value"
})

# Ques : Remove the Rating Column ?
df = df.drop(columns=["Rating"])
print(df)