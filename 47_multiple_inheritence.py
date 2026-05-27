class phone:
    def call(self):
        print("calling...")

class camera:
    def click_photo(self):
        print("clicking...")

class smartphone(phone, camera):
    def browse_internet(self):
        print("browsing internet....")

t1 = phone()
t1.call()
t2 = camera()
t2.click_photo()
t3 = smartphone()
t3.browse_internet()
t3.call()
t3.click_photo()