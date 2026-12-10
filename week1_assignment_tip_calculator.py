print("===========================================")
print("     TIP CALCULATOR")
print("===========================================")
#User input
bill = float(input("Enter the total bill amount (₦): "))
tip_percentage = float(input("Enter the tip percentage (e.g., 10 for 10%): "))
people = int(input("Enter the number of people splitting the bill: "))

#Calculations
tip = bill * (tip_percentage/100)
total = bill + tip
each_share = total/people

#Output
print(f"\nTip amount: {tip:.2f}")
print(f"Total bill (with tip): {total:.2f}")
print(f"Each person's share: {each_sshare:.2f}")