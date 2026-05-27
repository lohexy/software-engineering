import pytest
from cinema_booking import CinemaSession


def test_successful_booking():
    session = CinemaSession(movie_name="Інтерстеллар", is_adult_only=False, total_seats=50)
    assert session.book_tickets(user_age=20, seat_numbers=[5, 6]) is True
    assert 5 in session.booked_seats
    assert 6 in session.booked_seats


def test_booking_for_adult_movie_by_minor():
    session = CinemaSession(movie_name="Дедпул", is_adult_only=True, total_seats=50)
    with pytest.raises(PermissionError, match="Доступ заборонено"):
        session.book_tickets(user_age=16, seat_numbers=[10])


def test_booking_already_taken_seat():
    session = CinemaSession(movie_name="Аватар", is_adult_only=False, total_seats=50)
    session.book_tickets(user_age=25, seat_numbers=[12])

    with pytest.raises(ValueError, match="вже заброньовано"):
        session.book_tickets(user_age=30, seat_numbers=[12])


def test_booking_too_many_tickets():
    session = CinemaSession(movie_name="Бетмен", is_adult_only=False, total_seats=50)
    with pytest.raises(ValueError, match="не більше 6 квитків"):
        session.book_tickets(user_age=20, seat_numbers=[1, 2, 3, 4, 5, 6, 7])