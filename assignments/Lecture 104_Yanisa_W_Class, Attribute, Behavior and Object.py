from unicodedata import name


class Customer:
    name = ""
    lastname = ""
    age = 0

    def addCard(self):
        print("Added to ",self.name,self.lastname,"'s Cart")

Customer1 = Customer()
Customer1.name = "Yanisa"
Customer1.lastname = "Weerawattana"
Customer1.age = 20
Customer1.addCard()

Customer2 = Customer()
Customer2.name = "Somchai"
Customer2.lastname = "Sukjai"
Customer2.age = 25
Customer2.addCard()

Customer3 = Customer()
Customer3.name = "Somsri"
Customer3.lastname = "Deesuk"
Customer3.age = 32
Customer3.addCard()

Customer4 = Customer()
Customer4.name = "Thanawat"
Customer4.lastname = "Wongsakul"
Customer4.age = 28
Customer4.addCard()

Customer5 = Customer()
Customer5.name = "Pimchanok"
Customer5.lastname = "Rattanakul"
Customer5.age = 22
Customer5.addCard()

Customer6 = Customer()
Customer6.name = "Nattapong"
Customer6.lastname = "Thongchai"
Customer6.age = 35
Customer6.addCard()