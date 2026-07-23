print("_____Bank_Management_System_____")

import json
import random
import string
try:
    with open("bank_management.json","r") as bms:
        customers=json.load(bms)
except FileNotFoundError:
    customers=[]

def create_accounts():
    
    age=int(input("Enter your age : "))
    if age>=18:
        print("Ohky your are eligible to open bank account ")
        name=input("Enter your name : ")
        def aadhar_no():
            aadhars_no=input("Enter your aadhar no. : ")
            if len(aadhars_no)!=12 or not aadhars_no.isdigit():
                print("Sorry!! This aadhar no. is invalid. Please provide valid aadhar no..")
                return aadhar_no()
            return aadhars_no
        aadhar_no=aadhar_no()
        def phone_no():
            cust_no=input("Enter your phone no. : ")
            if len(cust_no)!=10 or not cust_no.isdigit():
                print("Sorry!! Your phone no. is incorrect please enter valid phone no..")
                return phone_no()
            return cust_no
        phone_no=phone_no()
        address=input("Enter your full address as per your aadhar card : ")
        dob=input("Enter your DOB (DD/MM/YYYY) : ")
        balance=int(input("Enter the initial amount to add in your bank account. : "))
        account_no=""
        for i in range(14):
            account_no +=random.choice(string.digits)
        customer = {
                    "Name": name,
                    "DOB": dob,
                    "Address": address,
                    "Aadhar_No": aadhar_no,
                    "Phone_No": phone_no,
                    "Account_No": account_no,
                    "Account_Balance": balance
                }
        customers.append(customer)
        print("Thanks!! Your account opening Successfully")
        with open("bank_management.json","w") as bms:
            json.dump(customers,bms,indent=4)
    else:
        print("Sorry! You must be at least 18 years old to open a bank account.")        

def view_accounts():
    with open("bank_management.json",'r') as bms:
        customers=json.load(bms)
        if not customers:
            print("Sorry!! There is no any accounts")
            return
        for i in customers:
            print(i)
def search_account():
      with open("bank_management.json",'r') as bms:
        customers=json.load(bms)
        if not customers:
            print("Sorry!! There is no any accounts to search ")
            return
        found=0
        cust_accNo=input("Enter your account number to search your account : ")
        for i in customers:
            if i["Account_No"].lower() == cust_accNo.lower():
                print(i)
                found +=1
                print("Your account search successfully")
                break
        if found ==0:
            print("Sorry!! Your account number is invalid please correct to search again!!.")
def delete_account():
    with open("bank_management.json",'r') as bms:
        customers=json.load(bms)
        if not customers:
            print("Sorry!! There is no any accounts to delete ")
            return
        found=0
        del_accNo=input("Enter your account number to delete your account permanently : ")
        for i in customers:
            if i["Account_No"]==del_accNo:
                customers.remove(i)
                found +=1
                
                with open("bank_management.json","w") as bms:
                    json.dump(customers,bms,indent=4)
                print("Your account deleted successfully..")
                break    
        if found==0:
            print("Sorry!! Your account number is invalid.")
def check_balance():
     with open("bank_management.json",'r') as bms:
        customers=json.load(bms)
        if not customers:
            print("Sorry!! There is no any accounts ")
            return
        found=0
        cust_accNo=input("Enter your account number to check your account balance : ")
        for i in customers:
            if i["Account_No"] == cust_accNo:
                print(i["Name"],"your account balance is ",i["Account_Balance"],".000cr")
                found +=1
                break
        if found ==0:
            print("Sorry!! Your account number is invalid")
            
                
def deposit_money():
     with open("bank_management.json",'r') as bms:
        customers=json.load(bms)
        if not customers:
            print("Sorry!! There is no any accounts ")
            return
        found=0
        cust_accNo=input("Enter your account number to add money to your account  : ")
        for i in customers:
            if i["Account_No"] == cust_accNo:
                cust_credit_money=int(input("Enter the money to credit in your account : "))
                found +=1
                i["Account_Balance"] +=cust_credit_money
                print(i["Name"],"Now your remaning total account balance is ",i["Account_Balance"],".000cr")
                
                with open("bank_management.json","w") as bms:
                    json.dump(customers,bms,indent=4)
                print("Money deposited successfully.")
                break    
        if found ==0:
            print("Sorry!! Your account number is invalid")
def withdraw_money():
     with open("bank_management.json",'r') as bms:
        customers=json.load(bms)
        if not customers:
            print("Sorry!! There is no any accounts ")
            return
        found=0
        cust_accNo=input("Enter your account number to withdraw money from your account : ")
        for i in customers:
            if i["Account_No"] == cust_accNo:
                found +=1
                cust_withdraw_money=int(input("Enter the withdraw money : "))
                if i["Account_Balance"] >= cust_withdraw_money:
                    
                    i["Account_Balance"] -=cust_withdraw_money
                    print(cust_withdraw_money,"withdraw successfully")
                    print(i["Name"],"now your remaning total account balance is ",i["Account_Balance"],".000cr")
                    with open("bank_management.json","w") as bms:
                        json.dump(customers,bms,indent=4)
                    break    
                else:
                    print("sorry!! Inssufficient Money")     
        if found ==0:
            print("Sorry!! Your account number is invalid")
while True:
    print("1. Create Account")
    print("2. View Accounts")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Check Balance")
    print("6. Search Account")
    print("7. Delete Account")
    print("8. Exit")
    choice=input("Enter your choice (1-8) : ")
    match choice:
        case "1":
            create_accounts()
        case "2":
            view_accounts()
        case "3":
            deposit_money()
        case "4":
            withdraw_money()
        case "5":
            check_balance()
        case "6":
            search_account()
        case "7":
            delete_account()
        case "8":
            print("Exit Goodbyee!!")
            break
        case _:
            print("Invalid choice!!")
            
            
            
            
            
            

        

    
    
            
    
    
    
