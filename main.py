# Expense Tracker Project

expensesList = [] # List of expenses in form of dictionary
print(" Welcome to Expense Tracker : ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expense")
    print("3. View Total Khrcha")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice : "))

# 01. ADD EXPENSES
    if(choice == 1):
        date = input("Kis Date par khrcha kiya tha? : ")
        category = input("Kis type ka khrcha kiya tha? (Food, Travel, Makeup, Books) : ")
        description = input("Aur Detail dedo : ")
        amount = float(input("Enter the Amount : "))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount
        }

        expensesList.append(expense)
        print(" \n DONE bro. Expense is added Successfully")

# 02. VIEW ALL EXPENSES
    elif(choice == 2):
        if( len(expensesList)==0 ):
            print("No Expenses Added. Jao pehle khrcha karo.")
        else:
            print("====== Ye y apka sara expense ======")
            count = 1
            for eachKharcha in expensesList:
                print(f"Kharch Number {count} -> {eachKharcha["date"]}, {eachKharcha["category"]}, {eachKharcha["description"]}, {eachKharcha["amount"]}")
                count = count + 1

# 03. VIEW TOTAL SPENDING
    elif(choice == 3):
        total = 0
        for eachKharcha in expensesList:
            total = total + eachKharcha["amount"]
        
        print("\n TOTAL KHRCHA = ", total)

# 04. EXIT
    elif(choice == 4):
        print("Dhanyawad aapne hmara System Use kiya")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")
