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
# | Bar Plot     | Category comparison    | plt.bar() / barh()  |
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
# Note: Sections 2-3 remain commented out; Section 4 runs both bar plots in
#       separate figures via plt.figure().


# --------------------------------------------------
# 2. LINE PLOT (TREND, STYLING & GRID)
# Colors     : "red"/"r", "green"/"g", "blue"/"b", "black"/"k", "#FF5733"
# Markers    : "o" (circle), "s" (square), "^" (triangle), "*" (star), "d" (diamond)
# Linestyles : "-" (solid), "--" (dashed), "-." (dash-dot), ":" (dotted)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales  = [10000, 15000, 12000, 20000, 25000, 30000]

plt.plot(
    months,
    sales,
    color="green",                                    # Line & marker color
    marker="o",                                       # Marker at each data point
    linestyle="--"                                    # Dashed connecting line
)
plt.title("Monthly Sales Report")                     # Chart heading
plt.xlabel("Month")                                   # Horizontal axis label
plt.ylabel("Sales")                                   # Vertical axis label
plt.grid()                                            # Adds background gridlines

# Output: Dashed green line climbing to peak Jun (30000), dipping in Mar (12000)


# --------------------------------------------------
# 3. MULTIPLE LINES (FIGSIZE, YLIM & LEGEND)
# - Call plt.figure(figsize=(w, h)) BEFORE plotting to set canvas size (inches).
# - Pass label=... on each plot so plt.legend() identifies each series.

months_m     = ["Jan", "Feb", "Mar", "Apr", "May"]
laptop_sales = [20, 25, 30, 35, 40]
mobile_sales = [40, 45, 35, 50, 55]

plt.figure(figsize=(8, 5))                            # Creates 8x5 inch canvas
plt.plot(months_m, laptop_sales, marker="o", label="Laptops")
plt.plot(months_m, mobile_sales, marker="s", label="Mobiles")
plt.title("Monthly Product Sales")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.ylim(0, 100)                                      # Fixes y-axis bounds (0 to 100)
plt.legend()                                          # Displays legend from `label` args

# Output: Two trend lines (circle vs square markers) with legend box


# --------------------------------------------------
# 4. BAR PLOT — VERTICAL (plt.bar) & HORIZONTAL (plt.barh)
# - plt.bar()  : Vertical bars (categories on X-axis, values on Y-axis).
# - plt.barh() : Horizontal bars (categories on Y-axis, values on X-axis);
#                useful when category labels are long (e.g., course names).
# - Pass a list to `color=` to color each bar individually, or a single string
#   to color all bars the same.

# --- Figure 1: Vertical Bar Plot (Per-Bar Colors) ---
products      = ["Laptop", "Mobile", "Tablet", "Watch"]
product_sales = [50, 120, 40, 90]

plt.figure()                                            # Opens Figure 1 (vertical bars)
plt.bar(
    products,
    product_sales,
    color=["orange", "red", "yellow", "skyblue"]        # Maps 1-to-1 with each product bar
)
plt.title("Product-Wise Sales")
plt.xlabel("Products")
plt.ylabel("Units Sold")
# Output: 4 separated vertical bars (orange, red, yellow, skyblue);
#         tallest is Mobile (120), shortest is Tablet (40)

# --- Figure 2: Horizontal Bar Plot (Long Labels) ---
courses = [
    "Python Programming",
    "Data Analytics",
    "Machine Learning",
    "SQL",
    "Statistics"
]
students = [120, 100, 90, 150, 80]

plt.figure(figsize=(9, 5))                             # Opens Figure 2 (14x5 in canvas)
plt.barh(courses, students, color="skyblue")            # Horizontal bars; all skyblue
plt.title("Students Enrolled in Different Courses")
plt.xlabel("Number of Students")                        # Numeric axis swaps to X in barh()
plt.ylabel("Courses")                                   # Category axis swaps to Y in barh()
# Output: 5 horizontal skyblue bars (bottom = Python Programming, top = Statistics);
#         longest is SQL (150), shortest is Statistics (80)

plt.show()                                              # Displays both Figure 1 and Figure 2
