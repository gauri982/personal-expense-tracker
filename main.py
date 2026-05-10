import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. LOAD DATA
# -----------------------------
df = pd.read_csv("data/expenses.csv")

# -----------------------------
# 2. CLEAN DATA
# -----------------------------
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day

# -----------------------------
# 3. ANALYSIS
# -----------------------------
category_spending = df.groupby("Category")["Amount"].sum()
monthly_spending = df.groupby("Month")["Amount"].sum()
payment_spending = df.groupby("Payment")["Amount"].sum()

# -----------------------------
# 4. VISUALIZATION
# -----------------------------

# Category Chart
plt.figure()
category_spending.plot(kind="bar")
plt.title("Category-wise Spending")
plt.savefig("outputs/category_chart.png")
plt.show()

# Monthly Chart
plt.figure()
monthly_spending.plot(kind="line", marker="o")
plt.title("Monthly Spending")
plt.savefig("outputs/monthly_chart.png")
plt.show()

# Payment Chart
plt.figure()
payment_spending.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Methods")
plt.savefig("outputs/payment_chart.png")
plt.show()