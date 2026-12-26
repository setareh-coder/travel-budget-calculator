destination = input("please enter your destination : ")
days =  int(input("how many days you are traveling : "))
nights = int(input("how many nights you stay : "))
people = int(input("how many people are you guys? "))
hotel_cost_per_night = float(input("how much it costs you per night per person : $"))
transportation_per_person = float(input("how much will it cost for transportation per person : $"))
food_per_person = float(input("how much does it cost per person per day for food : $"))
other_expenses = float(input("are there any other expenses ? if yes, enter please, if no, enter 0.\n "))

hotel_total_price = nights * people * hotel_cost_per_night
total_transportation = people * transportation_per_person
total_food = people * days * food_per_person
total_expense = hotel_total_price + total_transportation + total_food + other_expenses
price_per_person = round(total_expense / people, 2)
daily_expense_per_person = round(total_expense / (people * days) , 2)

print(f"your total expense of your travel to {destination} is ${total_expense:.2f}.")
print(f"Each person should pay ${price_per_person:.2f}.")
print(f"Each person's daily cost is ${daily_expense_per_person:.2f}")