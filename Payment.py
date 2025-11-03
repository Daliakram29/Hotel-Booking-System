from datetime import date

class Payment:
    def __init__(self, amount, guest, reservation, method):
        self.amount = amount
        self.guest = guest
        self.reservation = reservation
        self.method = method


    def process_payment(self, amount):
        if amount <=0:
            raise ValueError("amount must be positive")

        self.amount ==amount
        self.status = "paid"
        self.date= date.today()
        self.reservation.payments.append(self) #update the reservation automatically


    def refund_payment(self):
        if self.status =="paid":
            self.status ="refunded"
            self.refund_date =date.today()

        else:
            raise ValueError("Cannot refund: payment is not paid or already refunded.")


    def get_receipt(self):
        receipt = f"""
        --------Payment Receipt---------
        Guest: {self.guest.name}
        Reservation: Room {self.reservation.room.number}
        Amount Paid: ${self.amount}
        Method: {self.method}
        Date: {self.date}
        Status: {self.status}
        --------------------------------
"""
        return receipt







