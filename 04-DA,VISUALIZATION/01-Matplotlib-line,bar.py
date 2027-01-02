import matplotlib.pyplot as plt
import numpy as np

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
# Note: Every chart below opens in its own figure via `plt.figure()`, and a
#       single `plt.show()` at the end renders all figures together.


# --------------------------------------------------
# 2. LINE PLOT (TREND, STYLING & BASIC GRID)
# Colors     : "red"/"r", "green"/"g", "blue"/"b", "black"/"k", "#FF5733"
# Markers    : "o" (circle), "s" (square), "^" (triangle), "*" (star), "d" (diamond)
# Linestyles : "-" (solid), "--" (dashed), "-." (dash-dot), ":" (dotted)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales  = [10000, 15000, 12000, 20000, 25000, 30000]

plt.figure()                                            # Opens dedicated figure canvas
plt.plot(
    months,
    sales,
    color="green",                                      # Line & marker color
    marker="o",                                         # Marker at each data point
    linestyle="--"                                      # Dashed connecting line
)
plt.title("Monthly Sales Report")                       # Chart heading
plt.xlabel("Month")                                     # Horizontal axis label
plt.ylabel("Sales")                                     # Vertical axis label
plt.grid()                                              # Adds default background gridlines
# Output: Dashed green line climbing to peak Jun (30000), dipping in Mar (12000)


# --------------------------------------------------
# 3. MULTIPLE LINES (FIGSIZE, YLIM & LEGEND)
# - Call plt.figure(figsize=(w, h)) BEFORE plotting to set canvas size (inches).
# - Pass label=... on each plot so plt.legend() identifies each series.

months_m     = ["Jan", "Feb", "Mar", "Apr", "May"]
laptop_sales = [20, 25, 30, 35, 40]
mobile_sales = [40, 45, 35, 50, 55]

plt.figure(figsize=(8, 5))                              # Creates 8x5 inch canvas
plt.plot(months_m, laptop_sales, marker="o", label="Laptops")
plt.plot(months_m, mobile_sales, marker="s", label="Mobiles")
plt.title("Monthly Product Sales")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.ylim(0, 100)                                        # Fixes y-axis bounds (0 to 100)
plt.legend()                                            # Displays legend from `label` args
# Output: Two trend lines (circle vs square markers) with legend box


# --------------------------------------------------
# 4. BAR PLOT — VERTICAL (plt.bar) & HORIZONTAL (plt.barh)
# - plt.bar()  : Vertical bars (categories on X-axis, values on Y-axis).
# - plt.barh() : Horizontal bars (categories on Y-axis, values on X-axis);
#                useful when category labels are long (e.g., course names).
# - Pass a list to `color=` to color each bar individually, or a single string
#   to color all bars the same.

# --- Vertical Bar Plot (Per-Bar Colors) ---
products      = ["Laptop", "Mobile", "Tablet", "Watch"]
product_sales = [50, 120, 40, 90]

plt.figure()                                            # Opens vertical bar plot figure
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

# --- Horizontal Bar Plot (Long Labels) ---
courses = [
    "Python Programming",
    "Data Analytics",
    "Machine Learning",
    "SQL",
    "Statistics"
]
students = [120, 100, 90, 150, 80]

plt.figure(figsize=(9, 5))                              # Opens 9x5 inch canvas
plt.barh(courses, students, color="skyblue")            # Horizontal bars; all skyblue
plt.title("Students Enrolled in Different Courses")
plt.xlabel("Number of Students")                        # Numeric axis swaps to X in barh()
plt.ylabel("Courses")                                   # Category axis swaps to Y in barh()
# Output: 5 horizontal skyblue bars (bottom = Python Programming, top = Statistics);
#         longest is SQL (150), shortest is Statistics (80)


# --------------------------------------------------
# 5. GROUPED BAR PLOT & BAR WIDTH (SIDE-BY-SIDE COMPARISON)
# - Shift numeric x-positions so multiple bar series sit side by side instead
#   of overlapping:
#     * `x - width/2`             -> Shifts first bar to the left
#     * `x + width/2`             -> Shifts second bar to the right
#     * `width=0.35`              -> Controls bar thickness
#     * `plt.xticks(x, years)`    -> Re-centers category labels between pairs
#
# Common `width` Values in `plt.bar()`:
#   - width=0.2  -> Thin bars
#   - width=0.5  -> Medium bars
#   - width=0.8  -> Default width
#   - width=1.0  -> Wider bars (adjacent bars touch)

years     = ["2022", "2023", "2024", "2025"]
company_a = [100, 150, 180, 220]
company_b = [120, 140, 200, 210]

x = np.arange(len(years))                               # array([0, 1, 2, 3])
width = 0.35                                            # Thickness of each grouped bar

plt.figure(figsize=(9, 5))                              # Opens 9x5 inch canvas
plt.bar(x - width/2, company_a, width, label="Company A")
                                                        # Left bar at [-0.175, 0.825, 1.825, 2.825]
plt.bar(x + width/2, company_b, width, label="Company B")
                                                        # Right bar at [0.175, 1.175, 2.175, 3.175]
plt.xticks(x, years)                                    # Replaces numeric ticks with year labels
plt.title("Revenue Comparison")
plt.xlabel("Year")
plt.ylabel("Revenue")
plt.legend()
# Output: 4 pairs of side-by-side bars (2022-2025) comparing Company A vs Company B


# --------------------------------------------------
# 6. STACKED BAR PLOT (`bottom=` PARAMETER)
# - `bottom=y1` draws the second series starting on top of the first.
# - Pattern for 3+ stacked series:
#     plt.bar(x, y1)
#     plt.bar(x, y2, bottom=y1)
#     plt.bar(x, y3, bottom=np.array(y1) + np.array(y2))
#   Note: Plain Python lists concatenate with `+` (not element-wise addition);
#         use NumPy arrays or Pandas Series when summing `y1 + y2`.

months        = ["Jan", "Feb", "Mar", "Apr"]
online_sales  = [50, 60, 70, 80]
offline_sales = [30, 40, 35, 50]

plt.figure(figsize=(8, 5))                              # Opens 8x5 inch canvas
plt.bar(
    months, 
    online_sales, 
    label="Online Sales", 
    width=0.5
)
                                                        # Base bars (0 -> online_sales)
plt.bar(
    months,
    offline_sales,
    bottom=online_sales,                                # Starts directly above online_sales
    label="Offline Sales",
    width=0.3                                           # Narrower top cap (use 0.5 to match base)
)
plt.title("Online vs Offline Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.legend()
# Output: 4 stacked bars with combined totals [80, 100, 105, 130]


# --------------------------------------------------
# 7. CUSTOMIZING GRIDLINES (`plt.grid()`)
# - Control grid direction with `axis=`:
#     * plt.grid(True, axis="y")     -> Horizontal lines only
#     * plt.grid(True, axis="x")     -> Vertical lines only
#     * plt.grid(True, axis="both")  -> Both directions (default)

months_g = ["Jan", "Feb", "Mar", "Apr", "May"]
sales_g  = [100, 150, 120, 200, 180]

plt.figure()                                            # Fresh canvas (prevents overlapping Fig 6)
plt.plot(months_g, sales_g, marker="o", color="blue")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(
    True,                                               # Turns gridlines on
    axis="y",                                           # Horizontal gridlines only
    linestyle="--",                                     # Dashed lines
    color="gray",                                       # Grid color
    linewidth=0.8,                                      # Grid line thickness
    alpha=0.5                                           # Transparency (0 = invisible, 1 = solid)
)
# Output: Blue line plot with faint dashed horizontal gray gridlines


# --------------------------------------------------
# 8. ROTATING X-TICK LABELS (`plt.xticks(rotation=...)`)
# - Useful when category names are long or numerous so labels don't overlap.

cities     = ["Nagpur", "Mumbai", "Bengaluru", "Hyderabad", "Ahmedabad"]
city_sales = [100, 200, 180, 150, 120]

plt.figure()                                            # Opens city sales figure
plt.bar(cities, city_sales)
plt.xticks(rotation=45)                                 # Tilts city labels by 45 degrees
plt.title("City-wise Sales")
# Output: 5 bars with x-axis city names rotated 45 deg; tallest is Mumbai (200)


# --------------------------------------------------
# 9. VALUE LABELS ON BARS (`plt.bar_label()`)
# - `bars = plt.bar(...)` captures the `BarContainer` returned by `plt.bar()`.
# - `plt.bar_label(bars)` places each bar's numeric value directly above it.

subjects = ["Python", "SQL", "Maths", "ML"]
marks    = [85, 75, 90, 80]

plt.figure(figsize=(8, 5))                              # Opens 8x5 inch canvas
bars = plt.bar(subjects, marks, color="cornflowerblue") # Returns BarContainer object
plt.bar_label(bars)                                     # Prints 85, 75, 90, 80 on top of bars
plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
# Output: 4 cornflowerblue bars labeled 85, 75, 90, 80 right above each bar

plt.show()                                              # Displays all figures created above
