"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.pinPad import *
from tests.commons.commonElementTests_u import *

class Test_pinPad_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the PinPad

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                attributes
                keys
                real keyboard
    """

    coreClass = PinPad
    values = {"pinText": "Code"}

    def test_attributes(self):
        with self.assertRaises(TypeError):
            PinPad(pinText=1)
        with self.assertRaises(TypeError):
            self.instance.pinText = 1

    def test_keys(self):
        received = []
        assert (self.instance.set_pin_method(1), self.instance.set_pin_method(received.append)) == (False, True)
        assert (self.instance.give_focus(), self.instance.get_pin()) == (False, "")
        # an empty code is not an error
        self.instance.press_key("return")
        assert received == []

        for key in ["1", "2", "3", "erase", "4"]:
            self.instance.press_key(key)

        assert self.instance.get_pin() == "124"
        self.instance.press_key("return")
        assert (received, self.instance.get_pin()) == (["124"], "")

        for index in range(MAX_PIN_LENGTH + 2):
            self.instance.press_key("5")

        assert self.instance.get_pin() == "5" * MAX_PIN_LENGTH
        self.instance.clear_pin()
        assert self.instance.get_pin() == ""

    def test_real_keyboard(self):
        received = []
        self.instance.set_pin_method(received.append)
        self.instance.create_widget()
        field = self.instance.get_element("pinCode")
        field.receive_text("12a3")
        assert self.instance.get_pin() == "123"
        field.receive_return()
        assert received == ["123"]
        assert QtTool.has_text_field_own_keys(QtTool.get_text_fields(self.instance.get_widget())[0]) == True

    # the pad always has its own keys
    test_maximum_row_height = None
