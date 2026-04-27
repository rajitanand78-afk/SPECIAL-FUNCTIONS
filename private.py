class computor:
    def __init__(self):
        self.__maxprice=900

    def sell(self):
        print("THE SELLING PRICE OF THIS COMPUTOR IS {}".format(self.__maxprice))

    def changeit(self,price):
        self.__maxprice=price

c=computor()
c.sell()

c.__maxprice=89999
c.sell()

c.changeit(89999)
c.sell()
                