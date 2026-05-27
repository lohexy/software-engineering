class CinemaSession:
    def __init__(self, movie_name: str, is_adult_only: bool, total_seats: int):
        self.movie_name = movie_name
        self.is_adult_only = is_adult_only
        self.booked_seats = set()
        self.total_seats = total_seats

    def book_tickets(self, user_age: int, seat_numbers: list) -> bool:
        if not seat_numbers:
            raise ValueError("Необхідно обрати хоча б одне місце.")

        if len(seat_numbers) > 6:
            raise ValueError("За один раз можна забронювати не більше 6 квитків.")

        if self.is_adult_only and user_age < 18:
            raise PermissionError("Доступ заборонено: фільм тільки для повнолітніх.")

        for seat in seat_numbers:
            if seat < 1 or seat > self.total_seats:
                raise ValueError(f"Місце {seat} не існує в цьому залі.")
            if seat in self.booked_seats:
                raise ValueError(f"Місце {seat} вже заброньовано.")

        for seat in seat_numbers:
            self.booked_seats.add(seat)

        return True