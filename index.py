# WEEKLY ASSIGNMENT 2
# Write down steps with code examples / statements that you can use in calculating someones netpay after tax


# Function to return the employees salary
def salary():
    return 2000


# Function to calculate tax based on salary
def calculate_tax():
#tax_rate in percentage
    tax_rate = 10  
#converting percentage to decimal and multiplied by salary
    return salary() * (tax_rate / 100)

#calling the tax function
calculate_tax()


#  function to calculate the net pay function
def calculate_netpay():
    return salary() - calculate_tax()


calculate_netpay()
#displaying the final net pay
print(calculate_netpay())
