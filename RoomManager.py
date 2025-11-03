class RoomManager:
    def __init__(self):
        self.rooms=[]

    def addRoom(self, room):
        self.rooms.append(room)

    def find_room_by_number(self, number):
        for room in self.rooms:
            if room.number == number:
                return room
        return None

    def get_available_rooms(self):
        return [room for room in self.rooms if room.status == "available"]

    def update_room_status(self, number, new_status):
        room = self.find_room_by_number(number)
        if room:
            room.status = new_status
            return room
        return None