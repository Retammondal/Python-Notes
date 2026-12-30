import matplotlib.pyplot as plt

# ==================================================
# MATPLOTLIB: SUBPLOTS & OBJECT-ORIENTED API
# ==================================================
# 1. CORE CONCEPT, SYNTAX & INDEXING RULES
# - `plt.subplots()` creates a Figure containing a grid of multiple Axes
#   (individual plots) inside a single window / canvas.
#
# Syntax: fig, axes = plt.subplots(rows, columns, figsize=(w, h))
#   - fig     -> Entire figure (outer canvas / container)
#   - axes    -> Individual subplot(s) inside the figure
#   - rows    -> Number of subplot rows
#   - columns -> Number of subplot columns
#
# How `axes` Shape Changes with Grid Size:
# | Call                 | `axes` Type          | How to Access       |
# |----------------------|----------------------|---------------------|
# | plt.subplots()       | Single Axes object   | ax.plot(...)        |
# | plt.subplots(1, 2)   | 1D array (len 2)     | axes[0], axes[1]    |
# | plt.subplots(2, 1)   | 1D array (len 2)     | axes[0], axes[1]    |
# | plt.subplots(2, 2)   | 2D array (2 x 2)     | axes[row, col]      |
#
# Pyplot Approach vs Object-Oriented (OO) Approach:
# | Pyplot Approach (quick) | Object-Oriented Approach (subplots) |
# |-------------------------|-------------------------------------|
# | plt.plot()              | ax.plot()                           |
# | plt.title()             | ax.set_title()                      |
# | plt.xlabel()            | ax.set_xlabel()                     |
# | plt.ylabel()            | ax.set_ylabel()                     |
# | plt.xlim() / plt.ylim() | ax.set_xlim() / ax.set_ylim()       |
# | plt.grid()              | ax.grid()                           |
# | plt.legend()            | ax.legend()                         |
# | plt.tight_layout()      | fig.tight_layout()                  |
#
# Gotcha: Avoid calling `plt.figure()` right before `plt.subplots()`.
#         `plt.subplots()` already creates its own Figure — calling
#         `plt.figure()` before it opens an extra blank window.
#
# Note: Uncomment one section's `plt.subplots()` block at a time to view
#       that grid cleanly (Section 4 is active by default).


# --------------------------------------------------
# 2. SHARED SAMPLE DATA

months = ["Jan", "Feb", "Mar", "Apr"]
sales  = [20, 35, 30, 50]
profit = [5, 10, 8, 15]


# --------------------------------------------------
# 3. 1x2 SUBPLOT GRID (1D `axes` INDEXING)
# - `1, 2` creates 1 row and 2 columns -> `axes` is a 1D array:
#   * axes[0] -> Left plot
#   * axes[1] -> Right plot
# - `plt.tight_layout()` adjusts spacing automatically so titles and
#   axis labels do not overlap between subplots.

fig, axes = plt.subplots(1, 2, figsize=(10, 4))       # 1 row, 2 cols (10x4 in)

axes[0].plot(months, sales)                           # Left: line plot of sales
axes[0].set_title("Monthly Sales")                    # OO method uses set_title()

axes[1].bar(months, profit)                           # Right: bar plot of profit
axes[1].set_title("Monthly Profit")

plt.tight_layout()                                    # Prevents label/title overlap

# Output: Single 10x4 window with 2 side-by-side charts:
#         Left  -> Sales line climbing Jan (20) -> Feb (35) -> Mar (30) -> Apr (50)
#         Right -> Profit bars at Jan (5), Feb (10), Mar (8), Apr (15)


# --------------------------------------------------
# 4. 2x2 SUBPLOT GRID (2D `axes[row, col]` INDEXING)
# - `2, 2` creates 2 rows and 2 columns -> `axes` is a 2D array:
#   * axes[0, 0] -> Top-left      | axes[0, 1] -> Top-right
#   * axes[1, 0] -> Bottom-left   | axes[1, 1] -> Bottom-right
# - Note: `plt.figure()` omitted here because `plt.subplots(2, 2)` creates
#   its own Figure automatically.


fig, axes = plt.subplots(2, 2)                          # 2x2 grid (default ~6.4x4.8 in)

axes[0, 0].plot(months, sales, linewidth=1.1, color="red")
                                                        # Top-left: red line (width 1.1)
axes[0, 0].set_title("Line")

axes[0, 1].bar(months, sales)                           # Top-right: bar chart of sales
axes[0, 1].set_title("Bar")

axes[1, 0].scatter(months, sales)                       # Bottom-left: categorical scatter
axes[1, 0].set_title("Scatter")

axes[1, 1].hist(sales)                                  # Bottom-right: histogram (10 bins)
axes[1, 1].set_title("Histogram")                       # Bins across [20, 50], width = 3

fig.suptitle("Sales Overview (2x2 Grid)")               # Optional overall figure title
plt.tight_layout()                                      # Adjusts padding across all 4 plots

# Output: 2x2 grid showing Line, Bar, Scatter, and Histogram of `sales`
#         Histogram default 10 bins over [20, 50]: edges step by 3 (20, 23, ..., 50);
#         counts = [1, 0, 0, 1, 0, 1, 0, 0, 0, 1]


# --------------------------------------------------
# 5. USEFUL `plt.subplots()` PARAMETERS
# | Parameter | Purpose                               | Example             |
# |-----------|---------------------------------------|---------------------|
# | figsize   | Canvas (width, height) in inches      | figsize=(10, 4)     |
# | sharex    | Share x-axis ticks/limits across cols | sharex=True         |
# | sharey    | Share y-axis ticks/limits across rows | sharey=True         |
# | squeeze   | Returns 2D array even for 1x1 or 1x2  | squeeze=False       |
#
# Tip: Add `fig.suptitle("Title")` for one main heading above all subplots.

plt.show()