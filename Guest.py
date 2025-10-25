class Guest:# represents one guest
    def __init__(self, name, email, birthday, location, phone_num):
        self.name = name
        self.email = email
        self.birthday = birthday
        self.location = location
        self.phone_num = phone_num

    def __str__(self):
        return f"{self.name} ({self.email})"