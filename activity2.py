print("choose your car company")
print("1-toyota")
print("2-honda")
option = int(input("enter your choice: "))

if option == 1:
    print("choose your car")
    print("1-camry")
    print("2-corolla")
    toyota_option = int(input("enter your choice: "))
    if toyota_option == 1:
        print("camry")
    else:
        print("corolla")

elif option == 2:
    print("choose your car")
    print("1-civic")
    print("2-accord")
    honda_option = int(input("enter your choice: "))
    if honda_option == 1:
        print("civic")
    else:
        print("accord")

else:
    print("your option is wrong")