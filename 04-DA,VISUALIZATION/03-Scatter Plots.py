import matplotlib.pyplot as plt

# ==================================================
# MATPLOTLIB: SCATTER PLOTS & 3D VISUALIZATION
# ==================================================
# 1. CORE CONCEPT, USE CASES & plt.plot() vs plt.scatter()
# - Scatter Plot : Uses dots (points) to show the relationship between two
#                  numerical variables (e.g., X = Study Hours, Y = Marks).
#                  Each dot represents one record (one student's pair of values).
#
# When to Use It:
#   - Find relationships / correlation between two numerical variables.
#   - Identify trends, clusters, or patterns.
#   - Detect outliers (unusual data points far from the pattern).
#
# Key Difference:
# | Feature           | plt.plot()                     | plt.scatter()                   |
# |-------------------|--------------------------------|---------------------------------|
# | Appearance        | Usually connects points w/ line| Individual unconnected dots     |
# | Primary Use       | Trends over ordered x-axis     | Relationships & distributions   |
# | 3rd Feature (2D)  | Limited to separate lines      | Built-in color (c) & size (s)   |
#
# Adding a 3rd Feature in a Scatter Plot:
#   1. Color (`c`)  -> Map a 3rd numeric variable to dot color (+ colorbar).
#   2. Size  (`s`)  -> Map a 3rd numeric variable to dot area (bubble plot).
#   3. 3D Plot      -> Add a Z-axis using `projection='3d'`.
#
# Note: Uncomment one section's `plt.*` lines at a time to view that chart
#       without overlapping or pausing on multiple windows (Section 6 is active).


# --------------------------------------------------
# 2. BASIC SCATTER PLOT vs LINE PLOT (SCALE & CONNECTION)
# Why NOT plot `study_hours` (1-6) and `marks` (35-80) as two lines vs `student`?
# Because the y-axis spans 1-80, flattening `study_hours` near the bottom and
# hiding how the two variables move together. Scatter plots solve this directly.

student     = ['A', 'B', 'C', 'D', 'E', 'F']
study_hours = [1, 2, 3, 4, 5, 6]
marks       = [35, 45, 50, 60, 70, 80]

# --- Avoid: Dual Line Plot with Mismatched Ranges ---
# plt.plot(student, study_hours)                        # Range 1-6 (looks nearly flat)
# plt.plot(student, marks)                              # Range 35-80 (dominates y-axis)
# plt.show()

# --- Better: Scatter Plot (X = Study Hours, Y = Marks) ---
plt.scatter(study_hours, marks)                       # 6 unconnected dots rising up-right
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

# Output: 6 dots climbing steadily (1,35) -> (6,80); strong positive correlation (r ~ 1.00)

# --- Comparison: Connected Line Plot on Same X/Y ---
plt.figure()                                          # Starts a new separate canvas
plt.plot(study_hours, marks)                          # Connects the same 6 points with a line
plt.title("Study Hours vs Marks")

# Output: Single line connecting (1,35) through (6,80) instead of isolated dots


# --------------------------------------------------
# 3. 3-VARIABLE DATASET (SHARED BY SECTIONS 4-6)

study_hours = [5, 2, 8, 3, 6, 1, 7, 4, 9, 2]            # Range: 1 - 9
marks       = [72, 45, 91, 58, 80, 35, 65, 76, 88, 52]  # Range: 35 - 91  (r ~ 0.89 vs hours)
attendance  = [85, 60, 95, 72, 90, 55, 78, 88, 65, 80]  # Range: 55 - 95  (3rd feature)


# --------------------------------------------------
# 4. 3RD FEATURE USING COLOR (`c`, `cmap` & `colorbar()`)
# - c=attendance   : Assigns dot colors based on attendance values.
# - cmap='viridis' : Sets the colormap palette mapping low -> high values.
# - plt.colorbar() : Displays the vertical color scale explaining the values.
#
# Common Colormaps:
# | Colormap | Colors                                 |
# |----------|----------------------------------------|
# | viridis  | Purple -> Blue -> Green -> Yellow      |
# | plasma   | Purple -> Pink -> Orange -> Yellow     |
# | coolwarm | Blue -> White -> Red                   |
# | gray     | Black -> White                         |
# | hot      | Black -> Red -> Yellow -> White        |

plt.figure()
plt.scatter(study_hours, marks, c=attendance, cmap='viridis')
plt.colorbar(label="Attendance")                      # Adds legend bar on the right
plt.title("Study Hours vs Marks (Color = Attendance)")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

# Output: 10 dots colored dark purple (55) to bright yellow (95); note (9,88) is
#         blue-purple (attendance=65) while (8,91) is yellow (attendance=95)


# --------------------------------------------------
# 5. 3RD FEATURE USING SIZE (`s` — BUBBLE PLOT)
# - `s` controls marker AREA in points^2 (not radius).
# - Attendance values (55-95) already work visually; for very small or large
#   ranges (e.g., 0-1 or 1000-50000), scale `s` so dots stay readable.

plt.figure()
plt.scatter(study_hours, marks, s=attendance, c="skyblue")
plt.title("Study Hours vs Marks (Size = Attendance)")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

# Output: 10 skyblue bubbles; smallest dot at (1,35) [s=55], largest at (8,91) [s=95]


# --------------------------------------------------
# 6. 3RD FEATURE USING A 3D SCATTER PLOT (`projection='3d'`)
# - `add_subplot(111, projection='3d')`: `111` means 1x1 grid, 1st subplot.
# - On 3D axes (`ax`), use `ax.set_xlabel / set_ylabel / set_zlabel` instead
#   of `plt.xlabel` / `plt.ylabel`.

fig = plt.figure()                                      # Creates a figure container
ax = fig.add_subplot(111, projection='3d')              # Adds a 3D axes to the figure

ax.scatter(study_hours, marks, attendance)              # Plots (X, Y, Z) points in 3D space

ax.set_xlabel("Study Hours")                            # X-axis label
ax.set_ylabel("Marks")                                  # Y-axis label
ax.set_zlabel("Attendance")                             # Z-axis label
ax.set_title("Study Hours vs Marks vs Attendance")      # 3D plot heading

plt.show()                                              # Renders the active figure window
# Output: Interactive 3D cube with 10 points along Study Hours (X), Marks (Y),
#         and Attendance (Z); drag to rotate in desktop/interactive backends
