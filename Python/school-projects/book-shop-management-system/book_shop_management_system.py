import csv
f=open("BookShop.csv",'a',newline='')
wr=csv.writer(f)
f2=open("Customers.csv",'a',newline='')
rw=csv.writer(f2)
def uploadinventory():
    n=int(input("Enter the number of inventory you wish to add: "))
    for i in range(n):
        bname=input("Enter the book name: ")
        aname=input("Enter the author name: ")
        price=float(input("Enter the price of the book: "))
        s=[bname,aname,str(price)]
        wr.writerow(s)
        print("Inventory Added Successfully!!!")
with open("BookShop.csv",'r',newline='') as f:
    r=csv.reader(f)
    def buy(cname):
        ilist=list(r)
        print(ilist)
        buy=input("Enter the exact name of the book you wish to buy: ").strip()
        book_found=False
        for i in ilist:
            if i[0].lower()==buy.lower():
                try:
                    price = float(i[2])
                    payment_amount = float(input(f"The price for '{i[0]}' is Rs {price:.2f}. Enter the payment amount: "))
                    if payment_amount >= price:
                        print("Payment Successful!!!")
                        z=[cname,buy,price,payment_amount]
                        rw.writerow(z)
                        book_found=True
                        break
                    else:
                        print("Payment failed. The amount is insufficient.")
                        book_found=True
                        break
                except (ValueError, IndexError):
                    print(f"Error processing data for '{i[0]}'. The price may be invalid.")
                    book_found = True
                    break
        if not book_found==True:
            print(f"The book '{buy}' was not found in our list.")
    def customerlogin():
        print("Hello! What would you like to do today?\n1.Buy\n2.Sell")
        ch=int(input("Enter only your option number please: "))
        if ch==2:
            uploadinventory()
            print("Thank You For Your Donation!!!")
        elif ch==1:
            cname=input("Enter Your Name: ")
            buy(cname)
        else:
            print("Please enter only the given option numbers!!!")
    def employeelogin():
        print("Hello! What task brings you here today?\n1.Check Inventory\n2.Upload Inventory\n3.Check Customer Buying Records")
        cho=int(input("Enter only your option number please: "))
        if cho==1:
            for rec in r:
                print(rec)
        elif cho==2:
             uploadinventory()
        elif cho==3:
            with open("Customers.csv",'r',newline='') as fo:
                re=csv.reader(fo)
                for rec in re:
                    print(rec)
        else:
            print("Please enter only the given option numbers!!!")
    def openmenu():
        print("1.Customer Login\n2.Employee Login\n3.Exit")
        c=int(input("Enter only your option number please: "))
        if c==1:
            customerlogin()
        elif c==2:
            employeelogin()
        elif c==3:
            pass
        else:
            print("Please enter only the given option numbers!!!")
    print("Welcome To Online BookShop Portal!!!")
    openmenu()
    print("Thank You For Visiting Us!!! We Hope You Visit Us Again!!!")
f2.close()
