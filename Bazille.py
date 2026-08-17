#This program asks for your company name, truck number, and weight in tons, then prints your gravel price

company_name = input("What is your company name? ")
truck_number = int(input("What is you truck number? "))
weight = int(input("What is your weight in tons? "))



if weight < 14:
    gravel_price =200
elif weight >= 15:
    gravel_price = 400

print("Thank you for your business, " + company_name +"!" + " Your cost of gravel today is $" + str(gravel_price)+".")
