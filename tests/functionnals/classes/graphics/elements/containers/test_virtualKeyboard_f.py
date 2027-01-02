"""extra import"""
import unittest

from PySide6.QtCore import QPoint, Qt
from PySide6.QtTest import QTest

"""core imports"""
from classes.graphics.elements.containers.virtualKeyboard import *
from tests.commons.commonElementTests_f import *

class Test_virtualKeyboard_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the VirtualKeyboard

            heritage:
                CommonElementTests_f

            test scenarios (in addition to the inherited tests):
                the user writes with the finger in a window
                the keyboard of a locked window
    """

    coreClass = VirtualKeyboard
    values = {"keyboardLayout": "qwerty", "keyboardPage": "symbols", "keyboardIsUpper": True}

    def create_window(self, element: GraphicElement):
        window = GraphicElement.get_element_class("PagedWindow")(elementName="window", windowWidth=800, windowHeight=480, readOnly=False)
        window.add_page("home", "A")

        for number in range(9):
            window.add_page_element("home", GraphicElement.get_element_class("Card")(elementName=f"card{number}", readOnly=False))

        window.add_page_element("home", element)
        assert window.open() == True
        self.addCleanup(window.remove_widget)

        return window

    def touch(self, keyboard: VirtualKeyboard, name: str):
        key = next(element for element in keyboard.get_elements().values() if element.keyName == name and element.elementIsVisible)
        QTest.mousePress(key.get_widget(), Qt.MouseButton.LeftButton)
        QTest.mouseRelease(key.get_widget(), Qt.MouseButton.LeftButton)

    def test_functional_window(self):
        returned = []
        element = GraphicElement.get_element_class("TextInput")(elementName="field", readOnly=False)
        element.set_return_method(lambda field: returned.append(field.get_input()))
        window = self.create_window(element)
        field = QtTool.get_text_fields(window.get_widget())[0]
        keyboard = self.coreClass(elementName="keyboard", keyboardLayout="azerty", readOnly=False)
        keyboard.set_hide_method(window.hide_keyboard)
        scrollArea = window.get_covered_widgets()[0]
        area = scrollArea.geometry()

        assert window.show_keyboard(keyboard, field) == True
        assert window.get_keyboard() is keyboard
        # the field, at the end of the page, is above the keyboard
        assert field.mapTo(window.get_widget(), QPoint(0, field.height())).y() <= keyboard.get_widget().y()

        for name in ["shift", "l", "e", "a", "space", "symbols", "@", "letters", "erase", "1"]:
            self.touch(keyboard, name)

        assert element.get_input() == "Lea 1"
        self.touch(keyboard, "return")
        assert (returned, window.get_keyboard(), scrollArea.geometry()) == (["Lea 1"], None, area)
        assert (window.hide_keyboard(), window.show_keyboard("bad", field), window.show_keyboard(keyboard, None)) == (False, False, False)

    def test_functional_lock_screen(self):
        window = self.create_window(GraphicElement.get_element_class("TextInput")(elementName="field", readOnly=False))
        screen = GraphicElement.get_element_class("LockScreen")(elementName="screen", readOnly=False)
        keyboard = self.coreClass(elementName="keyboard", readOnly=False)
        assert window.show_keyboard(keyboard, QtTool.get_text_fields(window.get_widget())[0]) == True
        # the keyboard of the page does not stay above the locked screen
        assert (window.show_cover(screen), window.get_keyboard()) == (True, None)
        field = QtTool.get_text_fields(window.get_widget())[0]
        assert window.show_keyboard(keyboard, field) == True
        assert field.mapTo(window.get_widget(), QPoint(0, field.height())).y() <= keyboard.get_widget().y()
        self.touch(keyboard, "a")
        assert screen.get_element("lockPassword").get_input() == "a"
        assert window.hide_keyboard() == True
        assert screen.get_widget().y() == 0
