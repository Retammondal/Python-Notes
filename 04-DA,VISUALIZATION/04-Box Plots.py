import matplotlib.pyplot as plt

# ==================================================
# MATPLOTLIB: BOX PLOTS & OUTLIER DETECTION
# ==================================================
# 1. CHART SELECTION GUIDE, COMPONENTS & 5-NUMBER SUMMARY
#
# Complete Chart Selection Guide:
# | Requirement          | What are we trying to understand? | Chart        |
# |----------------------|-----------------------------------|--------------|
# | Monthly revenue      | Change over time                  | Line chart   |
# | Product sales        | Category comparison               | Bar chart    |
# | Revenue contribution | Proportions                       | Pie chart    |
# | Customer ages        | Numerical distribution            | Histogram    |
# | Price vs demand       | Relationship between variables    | Scatter plot |
# | Employee salaries    | Distribution and outliers         | Box plot     |
#
# Box Plot Components:
#   - Outlier             : Data point lying outside the whiskers (plotted as dots)
#   - Lower Whisker       : Extends to the smallest non-outlier value
#   - Lower Quartile (Q1) : 25th percentile (bottom/left edge of the box)
#   - Median (Q2)         : 50th percentile (line inside the box)
#   - Upper Quartile (Q3) : 75th percentile (top/right edge of the box)
#   - Upper Whisker       : Extends to the largest non-outlier value
#
# Interquartile Range & Outlier Bounds:
#   - IQR = Q3 - Q1                                     # Spread of middle 50% of data
#   - Lower Fence = Q1 - 1.5 * IQR
#   - Upper Fence = Q3 + 1.5 * IQR
#   - Typical outliers fall below Lower Fence or above Upper Fence.
#
# Five-Number Summary (commonly used to explain a box plot):
#   1. Minimum (lower whisker value)
#   2. First quartile (Q1)
#   3. Median (Q2)
#   4. Third quartile (Q3)
#   5. Maximum (upper whisker value)
#
# Note: Uncomment one section's `plt.*` lines at a time to view that chart
#       without overlapping or pausing on multiple windows (Section 3 is active).


# --------------------------------------------------
# 2. BASIC SINGLE BOX PLOT (DETECTING A LOW OUTLIER)
# - By default, `plt.boxplot()` draws vertically (`vert=True`), so the
#   numerical values sit on the Y-axis (`plt.ylabel` is usually clearer
#   than `plt.xlabel` for a vertical box plot).

data = [10, 45, 50, 52, 55, 58, 60, 62, 65, 68, 70, 75]

plt.boxplot(data)                                     # Plots vertical box + whiskers + fliers
plt.title("Box Plot Example")
plt.ylabel("Values")                                  # Vertical axis holds numeric values

# Output: Single vertical box with 1 low outlier dot at 10
#         Q1 = 51.5 | Median (Q2) = 59.0 | Q3 = 65.75 | IQR = 14.25
#         Fences  : [30.125, 87.125]                    # Values outside are outliers
#         Whiskers: lower = 45 | upper = 75             # Smallest/largest non-outliers
#         Outlier : [10]                                # 10 < 30.125 -> flagged as dot


# --------------------------------------------------
# 3. COMPARING MULTIPLE GROUPS HORIZONTALLY (`tick_labels` & `vert=False`)
# - Pass a list of lists (e.g., `[IT, HR]`) to compare distributions side by side.
# - `vert=False` rotates boxes horizontally so numeric values sit on the X-axis.
# - `tick_labels=` names each box on newer Matplotlib releases (older releases
#   used `labels=` for the same argument).

IT = [30000, 35000, 40000, 45000, 50000, 55000, 110000]
HR = [25000, 27000, 30000, 32000, 35000, 38000, 5000, 40000]

data = [IT, HR]                                         # One box rendered per inner list

plt.figure()                                            # Starts a fresh figure canvas
plt.boxplot(data, tick_labels=["IT", "HR"], vert=False) # Horizontal boxes labeled IT & HR
plt.title("Department-wise Salary Distribution")        # Chart heading
plt.xlabel("Salary")                                    # X-axis holds numeric values (vert=False)

plt.show()
# Output: 2 horizontal boxes (IT on bottom, HR on top), each showing 1 outlier
#         IT : Q1 = 37500 | Median = 45000 | Q3 = 52500 | IQR = 15000
#              Fences = [15000, 75000] | Whiskers = [30000, 55000] | Outlier = [110000]
#         HR : Q1 = 26500 | Median = 31000 | Q3 = 35750 | IQR = 9250
#              Fences = [12625, 49625] | Whiskers = [25000, 40000] | Outlier = [5000]


# --------------------------------------------------
# 4. COMMON `plt.boxplot()` PARAMETERS
# | Parameter    | Purpose                               | Example                  |
# |--------------|---------------------------------------|--------------------------|
# | vert         | Vertical (True) or horizontal (False) | vert=False               |
# | tick_labels  | Names for each box (older: labels)    | tick_labels=["IT", "HR"] |
# | showfliers   | Show or hide outlier dots             | showfliers=False         |
# | showmeans    | Display mean marker inside the box    | showmeans=True           |
# | patch_artist | Fill boxes with solid colors          | patch_artist=True        |
