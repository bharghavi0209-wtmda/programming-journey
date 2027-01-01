def concat(a,b):
    c= a+b
    return c
def repli(s,v):
    l=s*v
    return l
print("Welcome to Python choosing game!")
print("Menu: string / list / tuple")
c=input("Enter your option: ")
if c=='string':
    str1=input("Enter a string: ")
    print("Menu: string operations / functions1 / functions2")
    ch=input("Enter your option: ")
    if ch=='operations':
        print("Menu: concatenation / replication")
        cho1=input("Enter your option: ")
        if cho1=='concatenation':
            str2=input("Enter another string: ")
            print("Your answer is", concat(str1,str2))
        elif cho1=='replication':
            hi=int(input("Enter how many times you want to replicate: "))
            print("Your answer is", repli(str1,hi))
        else:
            print("Please choose from your options")
    elif ch=='functions1':
        print("Menu: length / title")
        cho2=input("Enter your option: ")
        if cho2=='length':
             print("Your answer is", len(str1))
        elif cho2=='title':
             print("Your answer is", str1.title())
        else:
            print("Please choose from your options")
    elif ch=='functions2':
        print("Menu: upper / lower")
        cho5=input("Enter your option: ")
        if cho5=='upper':
            print("Your answer is", str1.upper())
        elif cho5=='lower':
            print("Your answer is", str1.lower())
        else:
            print("Please choose from your options")
    else:
         print("Please choose from your options")
elif c=='list':
    lst1=list(input("Enter a list: "))
    print("Menu: list mutability / functions / deleting / operations")
    ch2=input("Enter your option: ")
    if ch2=='mutability':
        o=int(input("Enter the index of the value you want to change:"))
        cho3=input("Enter the value you want to change: ")
        lst1[o]=cho3
        print("Your answer is",lst1)
    elif ch2=='functions':
        print("Menu: length / min / max")
        cho4=input("Enter your option: ")
        if cho4=='length':
             print("Your answer is", len(lst1))
        elif cho4=='min':
            print("Your answer is", min(lst1))
        elif cho4=='max':
            print("Your answer is", max(lst1))
        else:
             print("Please choose from your options")
    elif ch2=='deleting':
        print("Menu: clear / remove / pop")
        cho6=input("Enter your option: ")
        if cho6=='clear':
            lst1.clear()
            print("Your answer is", lst1)
        elif cho6=='remove':
            e=input("Enter the value you want to remove: ")
            lst1.remove(e)
            print("Your answer is", lst1)
        elif cho6=='pop':
            h=int(input("Enter the index of the value you want to pop: "))
            print("Your answer is", lst1.pop(h),'and', lst1)
        else:
             print("Please choose from your options")
    if ch2=='operations':
        print("Menu: concatenation / replication")
        cho7=input("Enter your option: ")
        if cho7=='concatenation':
            lst2=list(input("Enter another list: "))
            print("Your answer is", concat(lst1,lst2))
        elif cho7=='replication':
            he=int(input("Enter how many times you want to replicate: "))
            print("Your answer is", repli(lst1,he))
        else:
            print("Please choose from your options")
    else:
         print("Please choose from your options")
elif c=='tuple':
    tup1=tuple(input("Enter a tuple: "))
    print("Menu:tuple functions / operations")
    ch3=input("Enter your option: ")
    if ch3=='operations':
        print("Menu: concatenation / replication")
        cho8=input("Enter your option: ")
        if cho8=='concatenation':
            tup2=tuple(input("Enter another tuple: "))
            print("Your answer is", concat(tup1,tup2))
        elif cho8=='replication':
            ho=int(input("Enter how many times you want to replicate: "))
            print("Your answer is", repli(tup1,ho))
        else:
            print("Please choose from your options")
    elif ch3=='functions':
        print("Menu: count / min / max")
        cho9=input("Enter your option: ")
        if cho9=='count':
            chi=(input("Enter what you want to count: "))
            print("Your answer is", tup1.count(chi))
        elif cho9=='min':
            print("Your answer is", min(tup1))
        elif cho9=='max':
            print("Your answer is", max(tup1))
        else:
            print("Please choose from your options")
    else:
            print("Please choose from your options")
else:
     print("Please choose from your options")
