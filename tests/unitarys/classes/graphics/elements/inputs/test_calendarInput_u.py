"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.calendarInput import *
from tests.commons.commonElementTests_u import *

class Test_calendarInput_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the CalendarInput

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                attributes
                shown dates
                next month
                touch
                receive change
    """

    coreClass = CalendarInput
    values = {"calendarMonth": "2027-01", "calendarChosenDate": "2027-01-08", "calendarMarkedDates": ["2027-01-05"]}
    badValues = {"calendarMonth": ["2027-13", "2027", "2027-01-01", 1, None], "calendarChosenDate": ["2027-02-30", 1, None], "calendarMarkedDates": ["2027-01-05", ["tomorrow"], [1]]}

    def test_attributes(self):
        calendar = CalendarInput()
        assert (calendar.calendarMonth, calendar.calendarChosenDate, calendar.calendarMarkedDates) == ("", "", [])
        # without month: the one of today
        assert f"{calendar.get_shown_month()[0]:04d}-{calendar.get_shown_month()[1]:02d}" == calendar.get_today()[:7]
        self.instance.calendarMarkedDates.append("2027-01-06")
        assert self.instance.calendarMarkedDates == ["2027-01-05"]

    def test_shown_dates(self):
        dates = self.instance.get_shown_dates()
        assert (len(dates), dates[:5], dates[34], dates[35:]) == (42, ["", "", "", "", "2027-01-01"], "2027-01-31", [""] * 7)

    def test_next_month(self):
        assert (self.instance.show_next_month(-1), self.instance.calendarMonth) == (True, "2026-12")
        assert (self.instance.show_next_month(), self.instance.show_next_month(), self.instance.calendarMonth) == (True, True, "2027-02")
        self.instance.calendarMonth = "9999-12"
        assert (self.instance.show_next_month(), self.instance.calendarMonth, CalendarInput().show_next_month()) == (False, "9999-12", False)

    def test_touch(self):
        received = []
        self.instance.set_change_method(received.append)
        # never drawn: nothing to touch
        self.instance.on_tap((10, 500))
        self.instance.place_parts(700, 800)
        # second line of the days: from the 4 to the 10
        self.instance.on_tap((50, 350))
        assert (received, self.instance.calendarChosenDate) == (["2027-01-04"], "2027-01-04")

        # place without day, out of the days, name of a day, name of the month
        for point in ((50, 250), (50, 790), (701, 350), (50, 150), (350, 50)):
            self.instance.on_tap(point)

        assert (received, self.instance.calendarMonth) == (["2027-01-04"], "2027-01")
        self.instance.on_tap((50, 50))
        assert self.instance.calendarMonth == "2026-12"
        self.instance.on_tap((650, 50))
        assert self.instance.calendarMonth == "2027-01"

    def test_receive_change(self):
        received = []
        self.instance.set_change_method(received.append)
        assert (self.instance.receive_change("2027-01-09"), self.instance.receive_change("tomorrow"), CalendarInput().receive_change("2027-01-09")) == (True, False, False)
        assert (received, self.instance.get_change_value()) == (["2027-01-09"], "2027-01-09")
