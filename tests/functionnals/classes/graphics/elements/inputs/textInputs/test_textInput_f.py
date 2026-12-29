"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.textInputs.textInput import *
from tests.commons.commonElementTests_f import *

class Test_textInput_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the TextInput

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                keyboard
    """

    coreClass = TextInput
    values = {"inputValue": "12", "inputMaxLength": 20}

    def test_scenario_keyboard(self):
        received = []
        self.instance.set_change_method(received.append)
        self.instance.inputValue = ""
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        self.instance.create_widget(window)
        QTest.keyClicks(self.instance._field, "12")
        assert self.instance.inputValue == "12"
        assert str(received[-1]) in ("12", "12.0")

        # the program changes the value: its method is not called
        count = len(received)
        self.instance.inputValue = "9"
        assert len(received) == count
        QtTool.close_widget(window)
