menuList = []
priceList = []

def showBill():
    totalPrice = 0
    print("--- My Food ---")
    for number in range(len(menuList)):
        print(menuList[number],priceList[number])
        totalPrice += int(priceList[number])
    print("total : ", totalPrice)


while True:
    menuName = input("Enter a menu: ")
    if(menuName.lower() == "exit"):
        break
    else:
        menuPrice = input("Enter a price: ")
        menuList.append(menuName)
        priceList.append(menuPrice)

showBill()


