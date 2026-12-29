import io
import unittest
from contextlib import redirect_stdout
from datetime import date
from unittest.mock import patch

import main
from main import Booking


def booking():
    return Booking(1, "Test Guest", "12 Example Street", date(2026, 10, 1), date(2026, 10, 4))


class BookingTest(unittest.TestCase):
    def test_bill_adds_room_food_and_service_charge(self):
        stay = booking()
        stay.choose_room(2)
        stay.order_food(4, 2)
        stay.order_food(2, 1)
        self.assertEqual(stay.nights, 3)
        self.assertEqual(stay.room_total, 9000)
        self.assertEqual(stay.food_total, 270)
        self.assertEqual(stay.grand_total, 10270)

    def test_check_out_must_be_after_check_in(self):
        with self.assertRaises(ValueError):
            Booking(1, "Test Guest", "12 Example Street", date(2026, 10, 4), date(2026, 10, 4))

    def test_rejects_choices_that_are_not_listed(self):
        stay = booking()
        with self.assertRaises(ValueError):
            stay.choose_room(9)
        with self.assertRaises(ValueError):
            stay.order_food(9, 1)
        with self.assertRaises(ValueError):
            stay.order_food(1, 0)


class MenuTest(unittest.TestCase):
    def run_program(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers), redirect_stdout(output):
            main.main()
        return output.getvalue()

    def test_full_visit(self):
        output = self.run_program(
            "1", "Test Guest", "12 Example Street", "2026-10-01", "2026-10-03",
            "2", "1", "3", "5", "2", "4", "5")
        self.assertIn("Grand total:     9,300", output)

    def test_recovers_from_mistakes(self):
        output = self.run_program(
            "4", "abc", "7",
            "1", "Test Guest", "12 Example Street", "tomorrow", "2026-10-03", "2026-10-01",
            "2026-10-01", "2026-10-03", "2", "9", "5")
        self.assertIn("enter the guest's details first", output)
        self.assertIn("must be after the check-in date", output)
        self.assertIn("isn't on the list", output)


if __name__ == "__main__":
    unittest.main()
