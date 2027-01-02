"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.virtualKeyboard import *
from tests.commons.commonElementTests_s import *

class Test_virtualKeyboard_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the VirtualKeyboard

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                what the user writes is never kept
    """

    coreClass = VirtualKeyboard
    values = {"keyboardLayout": "qwerty", "keyboardPage": "symbols", "keyboardIsUpper": True}

    def test_security_secret_text(self):
        window = GraphicElement.get_element_class("GraphicWindow")(elementName="window", readOnly=False)
        window.add_element(GraphicElement.get_element_class("PasswordInput")(elementName="password", readOnly=False))
        assert window.open() == True
        self.addCleanup(window.remove_widget)
        field = QtTool.get_text_fields(window.get_widget())[0]
        keyboard = self.coreClass(elementName="keyboard", readOnly=False)
        assert window.show_keyboard(keyboard, field) == True

        for key in "secret":
            keyboard.press_key(key)

        assert window.get_element("password").get_input() == "secret"
        assert "secret" not in str(keyboard) + str(keyboard.to_dict()) + str(keyboard.__dict__)
