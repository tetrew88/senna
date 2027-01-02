"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.calendarInput import *
from tests.commons.commonElementTests_s import *

class Test_slider_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the CalendarInput

            heritage:
                CommonElementTests_s
    """

    coreClass = CalendarInput
    values = {"calendarMonth": "2027-01", "calendarMarkedDates": ["2027-01-05"]}
