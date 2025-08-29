class MagicalContact:
    def __init__(self, name, email, phone):
        self.__name=name
        self.__email=email
        self.__phone=phone
    def get_name(self):
        return self.__name
    def get_email(self):
        return self.__email
    def get_phone(self):
        return self.__phone
    def set_email(self, email):
        self.__email = email
    def set_phone(self, phone):
        self.__phone = phone
    def describe(self):
        print("name",self.__name,"email",self.__email,"phone:",self.__phone)
class WizardOrWitch(MagicalContact):
    def __init__(self,name,email,phone,wand,house):
        MagicalContact.__init__(self,name,email,phone)
        if house not in ["gryffindor","hufflepuff","ravenclaw","slytherin"]:
            print("not found")
        self.__wand=wand
        self.__house=house
    def get_wand(self):
        return self.__wand["length"] + "   " + self.__wand["wood"] + "   " + self.__wand["core"]
    def get_house(self):
        return self.__house
    def describe(self):
        print("name",self.get_name(),"email:",self.get_email(),"phone:",self.get_phone(),
              "wand",self.get_wand(),"house:",self.__house)
class MagicalCreature(MagicalContact):
    def __init__(self,name,email,phone,species,tame):
        MagicalContact.__init__(self,name,email,phone)
        self.__species=species
        self.__tame=tame
    def get_species(self):
        return self.__species
    def is_tame(self):
        return self.__tame
    def describe(self):
        if self.__tame:
            tame_text = "tame"
        else:
            tame_text = "not tame"
        print("name",self.get_name(),"email",self.get_email(),"phone:",self.get_phone(),
              "species", self.__species, "   ", tame_text)
class MagicalContactBook:
    def __init__(self):
        self.__contacts = []
    def add_contact(self,c):
        self.__contacts.append(c)
    def list_contacts(self):
        for i in self.__contacts:
            i.describe()
    def find_contact(self,name):
        for i in self.__contacts:
            if i.get_name()==name:
                i.describe()
                return
        print("Not found!")
book = MagicalContactBook()
wand1 = {"length":"11 inches","wood":"Holly", "core":"phoenix feather"}
harry = WizardOrWitch("harry potter","harry@hogwarts.com","0123456789",wand1,"gryffindor")
book.add_contact(harry)
creature1 = MagicalCreature("dobby","dobby@elf.com","9876543210","house Elf",True)
book.add_contact(creature1)
book.list_contacts()
book.find_contact("Harry Potter")
book.find_contact("Voldemort")