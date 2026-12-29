import matplotlib.pyplot as plt

# ==================================================
# DATA ANALYTICS & VISUALIZATION (MATPLOTLIB BASICS)
# ==================================================
# 1. CORE CONCEPTS, DATA TYPES & LIBRARY COMPARISON
# - Data Analytics : Cleaning, examining, and modeling raw data to spot
#                    patterns and support decisions.
# - Data Visualiz. : Converting raw data/findings into charts, maps, and
#                    dashboards so people can grasp them quickly.
#
# What is a Dataset?
# - Structured data stored in tabular format (data = collection of information).
#   * Features -> Column names (attributes)
#   * Records  -> Rows (individual entries)
#
# Types of Data:
#   1. Numerical Data     : Age, salary, marks, temperature, days (int / float)
#   2. Categorical Data   : Gender, department, city, state
#   3. Date and Time Data : Date of enrollment, joining, or purchase
#   4. Text Data          : Customer feedback, reviews, comments, posts
#
# Chart Selection Guide:
# | Chart Type   | Best Used For          | Matplotlib Function |
# |--------------|------------------------|---------------------|
# | Line Plot    | Trend analysis         | plt.plot()          |
# | Bar Plot     | Category comparison    | plt.bar()           |
# | Pie Chart    | Part-to-whole / share  | plt.pie()           |
# | Histogram    | Numeric distribution   | plt.hist()          |
# | Scatter Plot | Correlation / relation | plt.scatter()       |
#
# Matplotlib vs Seaborn:
# | Matplotlib                               | Seaborn                                     |
# |------------------------------------------|---------------------------------------------|
# | Low-level plotting control               | Higher-level plotting functions             |
# | More manual customization                | Attractive default themes                   |
# | Useful for general-purpose plotting      | Particularly useful for statistical visuals |
# | Works with lists, arrays, and DataFrames | Designed to work smoothly with Pandas DFs   |
#
# Important: Seaborn is built on top of Matplotlib. They are complementary
#            libraries, not competing libraries.
#
# Note on Running This File:
# - Earlier `plt.*` / `plt.show()` calls are commented out so running the script
#   prints all console stats without pausing on every chart window. Uncomment
#   any single block to view that chart (Section 9 is active by default).

print("-------------------------2------------------------")
# --------------------------------------------------
# 2. BASIC LINE PLOT — STUDENT MARKS & SUMMARY STATS

students = ["Retam", "Rishob", "Rishita", "Anushka", "Aadrika", "Ridhimaan"]
marks = [85, 92, 67, 78, 95, 90]

print("Total Marks:", sum(marks))                       # Output: 507
print("Highest Marks:", max(marks))                     # Output: 95 (Aadrika)
print("Lowest Marks:", min(marks))                      # Output: 67 (Rishita)
print("Average Marks:", round(sum(marks) / len(marks), 2))
                                                        # Output: 84.5

# plt.plot(students, marks)                             # x-axis: students | y-axis: marks
# plt.title("Student Marks")                            # Chart heading
# plt.xlabel("Students")                                # Horizontal axis label
# plt.ylabel("Marks")                                   # Vertical axis label
# plt.show()                                            # Displays the figure window

print("-------------------------3------------------------")
# --------------------------------------------------
# 3. LINE PLOT — MONTHLY SALES TREND ANALYSIS

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [10000, 15000, 12000, 20000, 25000, 30000]

# Trend Analysis Questions:
# - In which months did sales increase?
inc_months = [months[i] for i in range(1, len(sales)) if sales[i] > sales[i - 1]]
print("Sales Increased In:", inc_months)                # Output: ['Feb', 'Apr', 'May', 'Jun']

# - In which months did sales decrease?
dec_months = [months[i] for i in range(1, len(sales)) if sales[i] < sales[i - 1]]
print("Sales Decreased In:", dec_months)                # Output: ['Mar'] (15000 -> 12000)

# - Which month recorded the highest sales?
peak_month = months[sales.index(max(sales))]
print("Highest Sales Month:", peak_month, max(sales))   # Output: Jun 30000

# plt.plot(months, sales)                               # Line plot highlights trend over time
# plt.title("Monthly Sales Trend")
# plt.xlabel("Months")
# plt.ylabel("Sales")
# plt.show()

print("-------------------------4------------------------")
# --------------------------------------------------
# 4. BAR PLOT — PRODUCT-WISE SALES COMPARISON

products = ["Laptop", "Mobile", "Tablet", "Watch"]
product_sales = [50, 120, 40, 90]

top_idx = product_sales.index(max(product_sales))       # Index of highest-selling product
print("Top Product:", products[top_idx], product_sales[top_idx])
                                                        # Output: Mobile 120

# plt.bar(products, product_sales)                      # Vertical bars compare discrete categories
# plt.title("Product_Wise_Sales")
# plt.xlabel("Products")
# plt.ylabel("Units Sold")
# plt.show()

print("-------------------------5------------------------")
# --------------------------------------------------
# 5. PIE CHART — CONTRIBUTION & SHARE DISTRIBUTION
# - `labels`  : Names for each slice
# - `autopct` : Formats percentage text shown on each slice ("%1.1f%%" -> 1 decimal)

# Example A: Daily Activity Distribution (from lists)
activities = ["Study", "Sleep", "Sports", "Entertainment", "Other"]
hours = [4, 7, 2, 3, 8]
print("Total Hours:", sum(hours))                       # Output: 24

# plt.pie(hours, labels=activities, autopct="%1.1f%%")  # Shows share of 24-hour day per activity
# plt.title("Daily Activity Distribution")
# plt.show()

# Example B: Monthly Expenses (from dictionary -> keys() & values())
expenses = {
    "Rent": 10000,
    "Food": 5000,
    "Travel": 2000,
    "Shopping": 3000,
    "Other": 2000
}
categories = list(expenses.keys())                      # Slice labels: ['Rent', 'Food', ...]
amounts = list(expenses.values())                       # Slice sizes:  [10000, 5000, ...]
print("Total Expenses:", sum(amounts))                  # Output: 22000 (Rent share: ~45.5%)

# plt.pie(amounts, labels=categories, autopct="%1.1f%%")
                                                        # Works well for budget share
# plt.title("Monthly Expense Breakdown")
# plt.show()

print("-------------------------6------------------------")
# --------------------------------------------------
# 6. HISTOGRAM — FREQUENCY DISTRIBUTION (CONTINUOUS DATA)
# - Shows how frequently numerical values fall within different ranges (bins).
# - Bar Plot compares separate categories; Histogram groups continuous numbers
#   into adjacent numeric intervals (default: 10 bins in Matplotlib).

dist_marks = [
    45, 56, 67, 78, 89,
    92, 34, 55, 66, 77,
    88, 91, 43, 59, 72,
    81, 85, 63, 74, 95
]
print("Records:", len(dist_marks), "| Range:", min(dist_marks), "-", max(dist_marks))
                                                        # Output: 20 | Range: 34 - 95

# plt.hist(dist_marks)                                  # Groups marks into bins automatically
#                                                       # (pass bins=5 to control bucket count)
# plt.title("Distribution of Student Marks")
# plt.xlabel("Marks")
# plt.ylabel("No of Students")
# plt.show()

print("-------------------------7------------------------")
# --------------------------------------------------
# 7. LINE PLOT WITH GRID — WEEKLY TEMPERATURE ANALYSIS

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temperature = [25, 27, 29, 30, 28, 26, 24]

# 1. Highest temperature  2. Lowest temperature  3. Average temperature
print("Highest Temp:", max(temperature), f"({days[temperature.index(max(temperature))]})")
                                                        # Output: 30 (Thu)
print("Lowest Temp:", min(temperature), f"({days[temperature.index(min(temperature))]})")
                                                        # Output: 24 (Sun)
print("Average Temp:", round(sum(temperature) / len(temperature), 2))
                                                        # Output: 27.0

# 4. Visualize the temperature data
# plt.plot(days, temperature)
# plt.title("Weekly Temperature")
# plt.xlabel("Days")
# plt.ylabel("Temperature")
# plt.grid()                                            # Adds background gridlines for easy reading
# plt.show()

print("-------------------------8------------------------")
# --------------------------------------------------
# 8. STYLING PLOTS — COLOR, MARKER & LINESTYLE
#
# Common Options Quick Reference:
# - Colors     : "red"/"r", "green"/"g", "blue"/"b", "black"/"k", "#FF5733"
# - Markers    : "o" (circle), "s" (square), "^" (triangle), "*" (star), "d" (diamond)
# - Linestyles : "-" (solid), "--" (dashed), "-." (dash-dot), ":" (dotted)

months_s = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales_s = [10000, 15000, 12000, 18000, 25000, 30000]

# plt.plot(
#     months_s,
#     sales_s,
#     color="green",                                    # Line & marker color
#     marker="o",                                       # Circle marker at each data point
#     linestyle="--"                                    # Dashed connecting line
# )
# plt.title("Monthly Sales Report")
# plt.xlabel("Month")
# plt.ylabel("Sales")
# plt.show()

print("-------------------------9------------------------")
# --------------------------------------------------
# 9. MULTIPLE LINES, FIGURE SIZE, Y-LIMIT & LEGEND
# - Call `plt.figure(figsize=(w, h))` BEFORE plotting to start a clean figure
#   with custom dimensions (width, height in inches).
# - Provide `label=...` on each `plt.plot()` so `plt.legend()` identifies them.
# - `plt.ylim(low, high)` sets the vertical axis range explicitly.

months_m = ["Jan", "Feb", "Mar", "Apr", "May"]
laptop_sales = [20, 25, 30, 35, 40]
mobile_sales = [40, 45, 35, 50, 55]

plt.figure(figsize=(8, 5))                              # Creates new 8x5 inch figure canvas
plt.plot(months_m, laptop_sales, marker="o", label="Laptops")
                                                        # 1st series: circle markers + legend label
plt.plot(months_m, mobile_sales, marker="s", label="Mobiles")
                                                        # 2nd series: square markers + legend label

plt.title("Monthly Product Sales")                      # Main chart title
plt.xlabel("Month")                                     # X-axis label
plt.ylabel("Units Sold")                                # Y-axis label
plt.ylim(0, 100)                                        # Fixes y-axis bounds from 0 to 100
plt.legend()                                            # Displays legend using the `label` args
plt.show()                                              # Renders the final chart window
