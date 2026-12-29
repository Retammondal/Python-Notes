import matplotlib.pyplot as plt

# ==================================================
# DATA ANALYTICS & VISUALIZATION (MATPLOTLIB BASICS)
# ==================================================
# 1. CORE CONCEPTS, DATA TYPES & COMPARISONS
# - Data Analytics : Cleaning, examining, and modeling raw data to spot
#                    patterns and support decisions.
# - Data Visualiz. : Turning raw data/findings into charts, maps, and
#                    dashboards so people can grasp them quickly.
# - Dataset        : Structured tabular data (Features = columns | Records = rows)
#
# Types of Data:
#   1. Numerical     : Age, salary, marks, temperature, days (int / float)
#   2. Categorical   : Gender, department, city, state
#   3. Date and Time : Date of enrollment, joining, or purchase
#   4. Text          : Customer feedback, reviews, comments, posts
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
# Note: Seaborn is built on top of Matplotlib (complementary, not competing).
#
# Bar Chart vs Histogram:
# | Bar Chart                                | Histogram                                   |
# |------------------------------------------|---------------------------------------------|
# | Used for categorical data                | Used for numerical data                     |
# | Bars generally have gaps                 | Adjacent bins generally touch               |
# | Categories can be rearranged             | Numerical intervals have a meaningful order |
# | Bar height represents category value     | Bar height represents frequency or density  |
#
# Note: Uncomment one section's `plt.*` lines at a time to view that chart
#       without pausing execution or overlapping plots.


# --------------------------------------------------
# 2. LINE PLOT (TREND, STYLING & GRID)
# Colors     : "red"/"r", "green"/"g", "blue"/"b", "black"/"k", "#FF5733"
# Markers    : "o" (circle), "s" (square), "^" (triangle), "*" (star), "d" (diamond)
# Linestyles : "-" (solid), "--" (dashed), "-." (dash-dot), ":" (dotted)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales  = [10000, 15000, 12000, 20000, 25000, 30000]

# plt.plot(
#     months,
#     sales,
#     color="green",                                    # Line & marker color
#     marker="o",                                       # Marker at each data point
#     linestyle="--"                                    # Dashed connecting line
# )
# plt.title("Monthly Sales Report")                     # Chart heading
# plt.xlabel("Month")                                   # Horizontal axis label
# plt.ylabel("Sales")                                   # Vertical axis label
# plt.grid()                                            # Adds background gridlines
# plt.show()
# Output: Dashed green line climbing to peak Jun (30000), dipping in Mar (12000)


# --------------------------------------------------
# 3. MULTIPLE LINES (FIGSIZE, YLIM & LEGEND)
# - Call plt.figure(figsize=(w, h)) BEFORE plotting to set canvas size (inches).
# - Pass label=... on each plot so plt.legend() identifies each series.

months_m     = ["Jan", "Feb", "Mar", "Apr", "May"]
laptop_sales = [20, 25, 30, 35, 40]
mobile_sales = [40, 45, 35, 50, 55]

# plt.figure(figsize=(8, 5))                            # Creates 8x5 inch canvas
# plt.plot(months_m, laptop_sales, marker="o", label="Laptops")
# plt.plot(months_m, mobile_sales, marker="s", label="Mobiles")
# plt.title("Monthly Product Sales")
# plt.xlabel("Month")
# plt.ylabel("Units Sold")
# plt.ylim(0, 100)                                      # Fixes y-axis bounds (0 to 100)
# plt.legend()                                          # Displays legend from `label` args
# plt.show()
# Output: Two trend lines (circle vs square markers) with legend box


# --------------------------------------------------
# 4. BAR PLOT (CATEGORY COMPARISON)

products      = ["Laptop", "Mobile", "Tablet", "Watch"]
product_sales = [50, 120, 40, 90]

# plt.bar(products, product_sales)                      # Vertical bars per category
# plt.title("Product-Wise Sales")
# plt.xlabel("Products")
# plt.ylabel("Units Sold")
# plt.show()
# Output: 4 separated bars; tallest is Mobile (120), shortest is Tablet (40)


# --------------------------------------------------
# 5. PIE CHART (LABELS, AUTOPCT, EXPLODE & STARTANGLE)
# - autopct="%1.1f%%" : Displays percentage with 1 decimal on each slice.
# - explode           : Pulls specific slices outward (0 = attached).
# - startangle=90     : Starts first slice at 12 o'clock instead of 3 o'clock.

expenses = {
    "Rent": 10000,
    "Food": 5000,
    "Travel": 2000,
    "Shopping": 3000,
    "Other": 2000
}
categories = list(expenses.keys())                      # Dict keys  -> slice labels
amounts    = list(expenses.values())                    # Dict values -> slice sizes
explode    = [0, 0.1, 0, 0, 0.3]                        # Pulls out Food (0.1) & Other (0.3)

# plt.pie(
#     amounts,
#     labels=categories,
#     autopct="%1.1f%%",
#     explode=explode,
#     startangle=90
# )
# plt.title("Monthly Expense Breakdown")
# plt.show()
# Output: Rent 45.5% | Food 22.7% | Travel 9.1% | Shopping 13.6% | Other 9.1%
#         (Total = 22000; Food slightly pulled out, Other pulled further out)


# --------------------------------------------------
# 6. HISTOGRAM (BINS, STYLING & DENSITY)
# - Default in Matplotlib is 10 bins; pass `bins=N` to set bucket count.
#           Bins are intervals (ranges) used to group numerical data in a histogram.
#           Each bin represents a range of values, and its bar shows how many data points fall within that range.
# - `density=True` scales bar heights so total area sums to 1 (probability
#   density) instead of raw counts. Omit it for raw counts ("Frequency").

marks = [
    25, 32, 35, 38, 42,
    45, 48, 50, 52, 55,
    58, 60, 62, 65, 68,
    70, 75, 80, 85, 90
]

plt.hist(marks, bins=5, color="skyblue", edgecolor="black")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Density")                                 # Use "Frequency" if density=False
plt.show()
# Output: 5 touching skyblue bars with black borders across [25, 90]
#         Bin edges   : [25, 38, 51, 64, 77, 90]
#         Raw counts  : [3, 5, 5, 4, 3]
#         Densities   : [0.0115, 0.0192, 0.0192, 0.0154, 0.0115] (area sum = 1.0)
