from datetime import date
class ReservationManager:
    def __init__(self):
        self.reservations=[] #store all reservation

    def is_room_available(self, room, check_in, check_out, exculde_reservation=None):
        for reservation in self.reservations:
            if exculde_reservation and reservation == exculde_reservation:
                continue
            if(
                room == reservation.room and
                check_in < reservation.check_out_date and
                check_out > reservation.check_in_date
            ):
                return False #means overlap found
        return True #no overlap, room is free

    def add_reservation(self, reservation):
        room = reservation.room
        check_in = reservation.check_in_date
        check_out = reservation.check_out_date
        if self.is_room_available(room, check_in, check_out):
            self.reservations.append(reservation)
        else:
            raise ValueError("Room is not available.")


    def update_reservation(self, reservation):
        room = reservation.room
        check_in = reservation.check_in_date
        check_out = reservation.check_out_date
        message="""
        1. Change dates
        2. Change room
        3. Update payment
        4. Cancel reservation
        5. Change status of reservation
        6. exit
        """
        print(message)
        user_choice=input(message)
        match user_choice:
            case "1":
                new_check_in = date.fromisoformat(input("What's date you want to change? "))
                new_check_out = date.fromisoformat(input("What's date you want to change? "))
                if self.is_room_available(room, new_check_in, new_check_out):
                    reservation.check_in_date= new_check_in
                    reservation.check_out_date= new_check_out

                else:
                    raise ValueError("Room is not available.")

            case "2":
                new_room = input("What's room you want to change? ")
                if self.is_room_available(new_room, check_in, check_out):
                    reservation.room = new_room
                else:
                    raise ValueError("Room is not available.")

            case "3":
                new_amount= input("How much did you pay? ")
                reservation.amount_paid = float(new_amount)

            case "4":
                reservation.cancel() #because we already have this method in Reservation class

            case "5":
                new_status = input("What's your new reservation status? ")
                reservation.update_status(new_status)


            case "6":
                return

            case _:
                raise ValueError(f"please choose number from 1 to 6: {message}")
