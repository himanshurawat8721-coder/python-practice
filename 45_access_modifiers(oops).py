class user:
    def __init__(self, name, password, following_list):
        self.name = name
        self.__password = password
        self._following_list = following_list

    def get_password(self):
        return self.__password

p1 = user("ram", 12334, "Babu, Shyam")
print(p1.get_password())
print(p1._following_list)


