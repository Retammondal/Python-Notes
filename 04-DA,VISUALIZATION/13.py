import matplotlib.pyplot as plt

students = [
    "Rahul", "Priya", "Amit",
    "Sneha", "Karan", "Neha",
    "Rohit", "Anjali"
]

branches = [
    "CS", "IT", "CS", "ME",
    "IT", "CS", "ME", "IT"
]

study_hours = [2, 4, 3, 5, 6, 4, 2, 5]
marks = [45, 75, 60, 80, 90, 70, 50, 85]


# What are the marks obtained by different students?
plt.bar(
    students,marks, 
    hatch=".",
    edgecolor="red",
    color="skyblue",
    linewidth=1.5,
    alpha=0.8
    )
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Comparison")
plt.grid()


# Are Study hours related to marks?
plt.figure()
plt.scatter(
    study_hours,marks,
    s=100,
    color="skyblue",
    marker="o",
    edgecolor="black",
    linewidth=1.5,
    label="Students"
    )
plt.legend()

# How are marks distributed?
plt.figure()
plt.boxplot(marks)
plt.ylabel("Marks")
plt.title("Student Marks Distribution")

# How many students belong to each Branch?
branch_name = ["CS", "IT", "ME"]
branch_counts = [
    branches.count("CS"),
    branches.count("IT"),
    branches.count("ME")
]
plt.figure()
plt.pie(
    branch_counts, 
    labels=branch_name,
    autopct=lambda pct: f"{pct * sum(branch_counts) / 100:.0f}"
    )


# ===========================================================================
plt.close('all')  # Close all previous plots

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12000, 15000, 13000, 18000, 22000, 25000]
# 1. Create a line chart.
# 2. Add a suitable title.
# 3. Label both axes.
# 4. Display markers.

plt.plot(
    months, sales,
    color = "green",
    linestyle = "-.",
    marker = "*",
    markersize = 13,
    markeredgewidth = 0.8,
    markerfacecolor="yellow",
    markeredgecolor = "black"
    )
plt.title("Monthwise Sales Chart")
plt.xlabel("Month -->")
plt.ylabel("Sales -->")
plt.grid()
plt.ylim(min(sales)-1000,max(sales)+1000)


departments = ["HR", "IT", "Sales", "Finance", "Marketing"]
employees = [20, 50, 35, 25, 30]

# 1. Create a vertical bar chart.
# 2. Change the bar color.
# 3. Add suitable labels.

plt.figure()
plt.bar(
    departments, employees, 
    color="skyblue",
    width=0.5,
    edgecolor='black',
    label="Reliance Company"
    )
plt.title("Employees count each Department")
plt.xlabel("Departments")
plt.ylabel("No. of Employees")
plt.legend()


departments = ["HR", "IT", "Sales", "Finance", "Marketing"]
employees = [10, 40, 42, 15, 10]
plt.bar(
    departments, employees, 
    color="red",
    width=0.5,
    edgecolor='black',
    label="Bajaj Company"
    )
plt.title("Employees count each Department")
plt.xlabel("Departments")
plt.ylabel("No. of Employees")
plt.legend()


plt.figure()
categories = ["Food", "Travel", "Books", "Shopping", "Other"]
expenses = [3000, 1500, 1000, 2000, 2500]

# 1. Calculate total expenses.
# 2. Calculate the percentage contribution of each category.
# 3. Create a pie chart.
# 4. Display percentages.

explode = [0,0.1,0,0.1,0.1]
plt.pie(
    expenses, 
    labels = categories,
    autopct = "%1.1f%%",
    explode = explode
    )

plt.close("all")
plt.figure()
marks = [
    35, 40, 45, 50, 55,
    60, 62, 65, 68, 70,
    72, 75, 78, 80, 85,
    88, 90, 92, 95, 98
]

# 1. Create a histogram.
# 2. Use 5 bins.
# 3. Add a title and labels.
# 4. Identify the approximate interval containing the highest number of students.

plt.hist(
    marks,
    bins=5,
    color="skyblue",
    edgecolor='black',
    label = "Marks"
)
plt.title("Marks Distribution Frequency")

# ===========================================================================
plt.close('all')  # Close all previous plots

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

plt.plot(x, y, linestyle="-", label="Solid")

plt.plot(
    x,
    [12,18,22,28,32],
    linestyle="--",
    label="Dashed"
)

plt.plot(
    x,
    [8,15,12,22,27],
    linestyle=":",
    label="Dotted"
)

plt.legend()


# ===========================================================================
plt.close('all')  # Close all previous plots

