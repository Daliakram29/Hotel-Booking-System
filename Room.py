class Room:
    def __init__(self, number, type, price, status):
        allowed_status = ["available", "booked", "occupied", "maintenance"]
        if status not in allowed_status:
            raise ValueError(f"Invalid status: {status}. Must be one of {allowed_status}")

        self.number = number
        self.type = type
        self.price = price
        self.status = status

    def __str__(self):
        return f"{self.number} ({self.type}) {self.price} ({self.status})"