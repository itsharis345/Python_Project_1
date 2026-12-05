from expense import Expense
import datetime
import calendar

def main():
    # main function
    User_expense=getuser()
    expense_file_Path="expense_file.csv"
    budget=2000
    saving(User_expense,expense_file_Path)
    summary(expense_file_Path, budget)
def getuser():
        exp_name=input("Write down you Expense : ")
        amount=float(input(f"What is the amount of the {exp_name}: "))
        category=[
                "Transport", 
                "Food", 
                "Home Appliances", 
                "Misc", 
                "Fun"]
        while True:
                for i,category_name in enumerate(category):
                    print(f"{i+1}. {category[i]}") 
                choose=int(input("Choose You category: "))-1
                if choose in range(len(category)):
                    new_expense=Expense(name=exp_name, category=category[choose], amount=amount)
                    return new_expense
                else:
                    print("Please Enter Number through 1-5")
def saving(expense: Expense, expense_file_path):
    print("Saving the expense to the file")
    with open(expense_file_path, "a") as f:
        f.write(f"{expense.name}, {expense.amount}, {expense.category}\n")         
def summary(expense_file_path, budget):
    print("Summary Generating: ")
    expenses: list[Expense]=[]
    with open(expense_file_path, "r") as f:
        lines=f.readlines()
        for line in lines:
            expense_name,expense_amount,expense_catogery=line.strip().split(",")
            expense_lines=Expense(
                name=expense_name,
                amount=float(expense_amount),
                category=expense_catogery,
            )
            expenses.append(expense_lines)
    amount_by_category={}
    for expense in expenses:
        key=expense.category.strip()
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
             amount_by_category[key] = expense.amount
    print("Total Spent In Each Category: ")
    for key, value in amount_by_category.items():
        print(f"{key}: {value}")
    total_spent=sum[[x.amount for x in expenses]]
    remaining_spent= budget-total_spent
    now = datetime.datetime.now()
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    remaining_days = days_in_month - now.day

    per_day_spent=remaining_spent/remaining_days
    print(f"Total spending per day now is {per_day_spent}")

if __name__== "__main__":
    main()