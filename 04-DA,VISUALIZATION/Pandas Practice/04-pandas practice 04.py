
import pandas as pd

data = {
    'Salesperson': ['Amit', 'Rahul', 'Amit', 'Priya', 'Rahul', 'Priya'],
    'Month': ['Jan', 'Jan', 'Feb', 'Jan', 'Feb', 'Feb'],
    'Sales': [10000, 15000, 12000, 18000, 17000, 20000]
}

df = pd.DataFrame(data)
# =============================================================================

print("----------------------1-----------------------")
# -----------------------------------------------------------------------------
# Ques : Total monthly sales by salesperson
monthly_sales = df.groupby(['Salesperson', 'Month'])['Sales'].sum()
print(monthly_sales)


print("----------------------2-----------------------")

# -----------------------------------------------------------------------------
# Ques : Who generated the most sales in Jan?
                                                            # Using reset_index() + sort_values() + iloc[0]
jan_sales = df[df['Month'] == 'Jan'].groupby('Salesperson')['Sales'].sum()
jan_sorted = jan_sales.reset_index().sort_values('Sales', ascending=False)
print(jan_sorted)
print(jan_sorted.iloc[0])
print(f"{jan_sorted["Salesperson"].iloc[0]} with {jan_sorted["Sales"].iloc[0]}")


print("----------------------3-----------------------")

# -----------------------------------------------------------------------------
# Ques : What were Amit's total sales across both months?
                                                            # Single-column groupby + .loc[] (label lookup)
total_by_person = df.groupby('Salesperson')['Sales'].sum()
print(total_by_person)
print(f"Amit's Total Sales: {total_by_person.loc['Amit']}")

# Direct filter alternative (when you only need one person)
amit_total = df[df['Salesperson'] == 'Amit']['Sales'].sum()
print(f"Amit's Total Sales (direct): {amit_total}")

print("----------------------4-----------------------")
# -----------------------------------------------------------------------------
# Ques : How much did Rahul sell in Feb?
# Concept: Compound boolean filtering with & and parentheses + .sum()
rahul_feb = df[
    (df['Month'] == 'Feb') &
    (df['Salesperson'] == 'Rahul')
]['Sales'].sum()
print(f"Rahul's Total Sales in Feb: {rahul_feb}")
