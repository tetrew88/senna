"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.textInputs.numberInput import *
from tests.commons.commonElementTests_u import *

class Test_numberInput_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the NumberInput

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                read number
                check input
                error border
                refused text
    """

    coreClass = NumberInput
    values = {"numberMinimum": -5, "numberMaximum": 50.5}
    badValues = {"numberMinimum": ["1", None, True, float("nan")], "numberMaximum": ["1", None, True, float("nan")]}

    def test_read_number(self):
        for text, number in [("12", 12), ("1,5", 1.5), ("1.5", 1.5), ("-3", -3), ("abc", None), ("", None), ("nan", None), ("inf", None)]:
            assert NumberInput.read_number(text) == number

    def test_check_input(self):
        for text, isAccepted, value in [("", True, None), ("12", True, 12), ("50,5", True, 50.5), ("51", False, None), ("-6", False, None), ("a", False, None)]:
            self.instance.inputValue = text
            assert (self.instance.check_input(text), self.instance.get_input()) == (isAccepted, value)

    def test_error_border(self):
        assert GRAPHIC_THEME_COLORS["error"] not in self.get_colors(self.get_picture(self.instance))
        self.instance.inputValue = "abc"
        assert GRAPHIC_THEME_COLORS["error"] in self.get_colors(self.get_picture(self.instance))

    def test_refused_text(self):
        received = []
        self.instance.set_change_method(received.append)
        self.instance.receive_text("abc")
        self.instance.receive_text("4")
        assert received == [4]
