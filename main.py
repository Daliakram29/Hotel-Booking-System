from ReservationManager import ReservationManager
from GuestManager import GuestManager
from RoomManager import RoomManager
from Room import Room
from Guest import Guest
from Reservation import Reservation
from Payment import Payment
from datetime import date


if __name__ == "__main__":
    guest_manager= GuestManager()
    room_manager = RoomManager()
    reservation_manager = ReservationManager()

    guest1 = Guest("Dalia", "dalia@example.com", "2004-06-01", "Odesa", "123456789")
    room1 = Room(203, "Single", 100, "available")
    room_manager.addRoom(room1)

    reservation1 = Reservation(guest1, room1, date(2025, 10, 30), date(2025, 11, 2), "booked", 0)
    reservation_manager.add_reservation(reservation1)

    payment1 = Payment(100, guest1, reservation1, "credit card")
    payment1.process_payment(100)
    reservation1.payments.append(payment1)

    print(reservation1)
    print(payment1.get_receipt())
    print(f"Balance: ${reservation1.get_balance()}")
    print(f"Fully paid? {reservation1.is_fully_paid()}")


