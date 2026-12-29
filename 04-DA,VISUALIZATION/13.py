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


# what are the marks obtained by different students?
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


# how this autopct working?

plt.show()