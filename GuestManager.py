class GuestManager:#stores many guests
    def __init__(self):
        self.guests=[]

    def add_guests(self, guest):
        self.guests.append(guest)

    def get_guests(self, index):
        return self.guests[index]

    def find_by_email(self, email):
        for guest in self.guests:
            if guest.email == email:
                return guest
        return None