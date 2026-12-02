from expense import Expense


def main():
    User_expense=getuser()
    expense_file_Path="expense_file.csv"
    saving(User_expense,expense_file_Path)
    summary(expense_file_Path)

    pass
def getuser():
        exp_name=input("Write down you Expense: ")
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
def summary(expense_file_path):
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
    amount_by_category:{ }
    for expense in expenses:
        key=expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
             amount_by_category[key] = expense.amount
    
if __name__== "__main__":
    main()