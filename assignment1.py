# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = 100  # encapsulation (private attribute)

    def use(self, hours):
        if self.__battery > 0:
            self.__battery -= hours * 10
            if self.__battery < 0:
                self.__battery = 0
            print(f"Used for {hours} hours. Battery now at {self.__battery}%.")
        else:
            print("Battery empty! Please charge.")

    def charge(self):
        self.__battery = 100
        print("Phone fully charged!")

    def get_battery(self):
        return self.__battery


# Inherited class
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  # call parent constructor
        self.gpu = gpu

    def play_game(self, game):
        print(f"Playing {game} with {self.gpu} graphics power! 🎮")
        self.use(2)  # gaming drains more battery


# Create objects
phone1 = Smartphone("Samsung", "S22", "256GB")
phone2 = GamingPhone("Asus", "ROG 6", "512GB", "Adreno GPU")

# Test methods
phone1.use(3)
print("Battery left:", phone1.get_battery(), "%")

phone2.play_game("PUBG")
print("Battery left:", phone2.get_battery(), "%")
