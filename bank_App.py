user_name = 'Paul'
user_acc_num = '1234567'
user_balance = 0.0
user_pin = '1234'

### Function to save money
def save_money(acc_holder : str , acct_num : str , amount : float):
    global user_balance
    if acc_holder == user_name and acct_num == user_acc_num:
        user_balance += amount

### Function to show balance
def show_balance(acc_pin , acc_num):
    global user_balance
    if acc_pin == user_pin and acc_num == user_acc_num:
        return f'{acc_num}, your balance is {user_balance}'
### Function to save money
def withdraw_money(acc_holder : str , pin , acct_num : str , amount : float):
    global user_balance
    if acc_holder == user_name and pin == user_pin and acct_num == user_acc_num:
        user_balance -= amount
        return f'{acc_holder}, you have withdrawn {amount} successfully'
    
save_money('Paul' , '1234567' , 5000)
save_money('Paul' , '1234567' , 3000)
save_money('Paul' , '1234567' , 500)
save_money('Paul' , '1234567' , 2000)
your_money = withdraw_money('Paul' ,'1234' , '1234567' , 1650)
print(your_money)
your_money = withdraw_money('Paul' ,'1234' , '1234567' , 650)
print(your_money)
your_money = withdraw_money('Paul' ,'1234' , '1234567' , 2650)
print(your_money)


bal = show_balance('1234' , '1234567')
print(bal)
        