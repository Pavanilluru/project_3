rent = int(input("Enrer total rent: "))
electricity = int(input("Enter electricity bill: "))
food = int(input("Enter Food cost: "))
people = int(input("Enter number of people sharing: "))

total_expence = rent + electricity + food
per_person = total_expence / people

print("Each person will pay =", per_person)