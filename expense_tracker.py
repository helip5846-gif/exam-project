import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class ExpenseTracker:
    def __init__(self):
        self.df = pd.read_csv("expenses.csv")
        self.df["Date"] = pd.to_datetime(
            self.df["Date"], errors="coerce")
        self.df["Amount"] = pd.to_numeric(
            self.df["Amount"], errors="coerce")
        self.df = self.df.dropna()
        self.df = self.df[self.df["Amount"] > 0]

    def add_expense(self, date, amount, category, description):
        categories = ["Food", "Transport",
                      "Utilities", "Entertainment"]
        date = pd.to_datetime(date, errors="coerce")

        if amount > 0 and category in categories and pd.notna(date):
            self.df.loc[len(self.df)] = [
                date, amount, category, description]
            self.df.to_csv("expenses.csv", index=False)
            print("Expense Added")
        else:
            print("Invalid Input")

    def get_summary(self):
        a = self.df["Amount"].to_numpy()
        print("Total Expense:", np.sum(a))
        print("Average Expense:", np.mean(a) if len(a) else 0)

    def filter_expenses(self, condition):
        print(self.df[self.df["Category"] == condition])

    def generate_report(self):
        if self.df.empty:
            print("No expenses")
            return

        self.get_summary()
        g = self.df.groupby("Category")["Amount"].sum()
        m = self.df.groupby(
            self.df["Date"].dt.to_period("M"))["Amount"].sum()

        print("Category-wise Expense:\n", g)
        print("Top Category:", g.idxmax())
        print("Top Month:", m.idxmax())
        print("Monthly Average:", m.mean())
        print("Percentage:\n", g / g.sum() * 100)

        # Bar Chart
        sns.barplot(x=g.index, y=g.values)
        plt.title("Expense by Category")
        plt.xlabel("Category")
        plt.ylabel("Amount")
        plt.show()

        # Line Graph
        plt.plot(m.index.astype(str), m.values)
        plt.title("Monthly Spending")
        plt.xlabel("Month")
        plt.ylabel("Amount")
        plt.show()

        # Pie Chart
        plt.pie(g, labels=g.index, autopct="%1.1f%%")
        plt.title("Expense Distribution")
        plt.show()

        # Histogram
        plt.hist(self.df["Amount"], bins=5, edgecolor="black")
        plt.title("Expense Frequency")
        plt.xlabel("Amount")
        plt.ylabel("Frequency")
        plt.show()


e = ExpenseTracker()

while True:
    print("\n1. Add Expense")
    print("2. Show Expenses")
    print("3. Summary")
    print("4. Filter Expense")
    print("5. Generate Report")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        date = input("Enter Date (YYYY-MM-DD): ")
        try:
            amount = float(input("Enter Amount: "))
            category = input("Enter Category: ")
            description = input("Enter Description: ")
            e.add_expense(date, amount, category, description)
        except ValueError:
            print("Enter valid amount")

    elif choice == "2":
        print(e.df)

    elif choice == "3":
        e.get_summary()

    elif choice == "4":
        e.filter_expenses(category)

    elif choice == "5":
        e.generate_report()

    elif choice == "6":
        break

    else:
        print("Invalid Choice")