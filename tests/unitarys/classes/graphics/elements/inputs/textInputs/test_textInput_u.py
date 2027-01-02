"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.textInputs.textInput import *
from tests.commons.commonElementTests_u import *

class Test_textInput_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the TextInput

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                receive change
                field
                get input
    """

    coreClass = TextInput
    values = {"inputValue": "12", "inputMaxLength": 20}
    badValues = {"inputValue": [1, None], "inputMaxLength": [0, "1", GRAPHIC_TEXT_MAX_LENGTH + 1]}

    def test_receive_change(self):
        assert self.instance.receive_change("5") == True
        assert (self.instance.inputValue, self.instance.get_change_value()) == ("5", "5")

        for value in [5, "1" * (self.instance.inputMaxLength + 1)]:
            assert self.instance.receive_change(value) == False

        assert self.coreClass().receive_change("5") == False
        assert self.instance.inputValue == "5"

    def test_field(self):
        widget = self.instance.create_widget()
        field = self.instance._field
        assert (field.text(), field.x(), field.width()) == ("12", GRAPHIC_FIELD_MARGIN, 200 - 2 * GRAPHIC_FIELD_MARGIN)
        self.instance.inputValue = "13"
        assert field.text() == "13"
        self.instance.elementIsEnabled = False
        assert field.isEnabled() == False
        self.instance.place([0, 0, 100, 50])
        QtTool.show_widget(widget)
        assert field.width() == 100 - 2 * GRAPHIC_FIELD_MARGIN

    def test_get_input(self):
        assert self.instance.get_input() == "12"

    def test_return_method(self):
        received = []
        assert self.instance.give_focus() == False
        widget = self.instance.create_widget()
        # without method, nothing happens
        QTest.keyClick(self.instance._field, Qt.Key.Key_Return)
        assert (self.instance.set_return_method(1), self.instance.set_return_method(received.append)) == (False, True)
        QTest.keyClick(self.instance._field, Qt.Key.Key_Return)
        assert received == [self.instance]
        assert self.instance.give_focus() == True
