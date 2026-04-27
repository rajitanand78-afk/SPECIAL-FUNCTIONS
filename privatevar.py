class mYclass:
    __privatevar=995

    def __privatemeth(self):
        
        print("this is a private method")

    def hello(self):
        print("THE VALUE OF THE PRIVATE VARIABLE IS",self.__privatevar)
        self.__privatemeth()

b=mYclass()
b.hello()

        
            