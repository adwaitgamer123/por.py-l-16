class india:
    def capital(self):
        print("New Delhi is the Capital of India")
    def language(self):
        print("Hindi is the most Talken  Language of India")
    def type(self):
        print("India is a Developing Country ") 
class usa:
    def capital(self):
        print("Washington, D.C is the Capital of USA")
    def language(self):
        print("English is the Primary Language of USA")
    def type(self):
        print("USA is a Developed Country ")

obj_india = india()
obj_usa = usa()

for country in (obj_india,obj_usa):
    country.capital()
    country.language()
    country.type()


