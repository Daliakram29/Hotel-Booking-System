class Reservation:
    def __init__(self, guest, room, check_in_date, check_out_date, status, amount_paid):
        self.guest = guest
        self.room = room
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.status = status
        self.amount_paid = amount_paid

    def nights(self):
        return (self.check_out_date - self.check_in_date).days

    def total_price(self, room):
        return self.nights() * self.room.price


    def payment_status(self, room):
        total = self.total_price()
        if self.amount_paid == 0:
            return "unpaid"
        elif self. amount_paid < total:
            return "partial"
        else:
            return "paid"

    def update_status(self, new_status):
        allowed_status= ["booked", "checked_in", "checked_out", "cancelled"]
        if new_status not in allowed_status:
            raise ValueError(f"Invalid status: {new_status}. Must be one of {allowed_status}")
        self.status = new_status
        if new_status == "checked_in":
            self.room.status = "occupied"
        elif new_status == "checked_out":
            self.room.status = "available"

        return self.status

    def cancel(self):
        if self.status == "booked":
            self.status = "cancelled"
        elif self.status == "checked_in" or self.status == "checked_out":
            raise ValueError (f"Cannot cancel {self.status} reservation")
        else:
            raise ValueError(f"Cannot cancel reservation with status: {self.status}")


    def __str__(self):
        return(
            f"Reservation for {self.guest.name} in Room: {self.room.number}\n"
            f"From {self.check_in_date} to {self.check_out_date}\n"
            f"Status: {self.status}, Payment: {self.payment_status()}, Paid: {self.amount_paid}/{self.total_price()}" #how much the guest has paid/the total amount



        )