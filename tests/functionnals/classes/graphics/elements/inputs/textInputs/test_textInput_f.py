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
                added in an open window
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

    def test_scenario_added_in_an_open_window(self):
        window = GraphicElement.get_element_class("GraphicWindow")(windowTitle="test", readOnly=False)
        assert window.open() == True

        # the field is created after the drawing of its element: Qt does not show it alone
        assert window.add_element(self.instance) == True
        assert self.instance._field.isVisible() == True

        # the field follows its element
        self.instance.elementIsVisible = False
        assert self.instance._field.isVisible() == False
        self.instance.elementIsVisible = True
        assert self.instance._field.isVisible() == True
        window.close()
