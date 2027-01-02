"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.virtualKeyboard import *
from tests.commons.commonElementTests_u import *

class Test_virtualKeyboard_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the VirtualKeyboard

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                attributes
                field
                capitals
                accents
                keys which write nothing
                size
    """

    coreClass = VirtualKeyboard
    values = {"keyboardLayout": "qwerty", "keyboardPage": "symbols", "keyboardIsUpper": True}

    def setUp(self):
        CommonElementTests_u.setUp(self)
        self.hidden = []
        self.window = QtTool.create_window("test", 800, 480)
        self.field = QtTool.create_text_field(self.window)
        self.keyboard = self.coreClass(elementName="keyboard", keyboardLayout="azerty", readOnly=False)
        assert self.keyboard.set_hide_method(lambda: self.hidden.append(1)) == True
        self.keyboard.create_widget(self.window)
        self.keyboard.move_widget((0, 200, 800, 280))
        assert self.keyboard.set_field(self.field) == True
        self.addCleanup(QtTool.delete_widget, self.window)
        self.addCleanup(self.keyboard.remove_widget)

    def get_key(self, name: str):
        return next((element for element in self.keyboard.get_elements().values() if element.keyName == name and element.elementIsVisible), None)

    def press(self, *names):
        for name in names:
            key = self.get_key(name)
            key.receive_gesture(TOUCH_PRESS, (5, 5))
            key.receive_gesture(TOUCH_RELEASE, (5, 5))

        return self.field.text()

    def test_attributes(self):
        for name, value in [("keyboardLayout", "unknown"), ("keyboardLayout", 1), ("keyboardPage", "other"), ("keyboardIsUpper", 1)]:
            with self.assertRaises(TypeError):
                VirtualKeyboard(**{name: value})
            with self.assertRaises(TypeError):
                setattr(self.keyboard, name, value)

    def test_field(self):
        assert self.keyboard.get_field() is self.field
        assert self.keyboard.set_field(None) == self.keyboard.set_field(self.window) == self.keyboard.set_hide_method(1) == False
        number = QtTool.create_text_field(self.window)
        assert QtTool.set_text_field_number(number) == True
        assert (self.keyboard.set_field(number), self.keyboard.keyboardPage, self.get_key("a")) == (True, "numbers", None)
        assert self.coreClass(elementName="keyboard").set_field(self.field) == False
        self.keyboard.remove_widget()
        assert self.keyboard.get_field() is None

    def test_capitals(self):
        assert self.press("shift", "a", "a") == "Aa"
        # two fast touches: the capitals stay until the next touch
        assert self.press("shift", "shift", "b", "b", "shift", "b") == "AaBBb"
        # two slow touches: nothing changes
        self.press("shift")
        self.keyboard._shiftTime = 0
        assert self.press("shift", "c") == "AaBBbc"

    def test_accents(self):
        self.press("shift", "e")
        self.keyboard.hold_key("e")
        assert self.get_key("1") is None
        assert self.press("É") == "É"
        assert self.get_key("1") is not None

        # another key: the letter stays, and the accents leave
        self.press("e")
        self.keyboard.hold_key("e")
        assert self.press("t") == "Éet"
        assert self.get_key("1") is not None

        # keys without accent
        self.keyboard.hold_key("shift")
        self.keyboard.hold_key("t")
        assert self.get_key("1") is not None

    def test_actions(self):
        returned = []
        QtTool.set_return_method(self.field, lambda: returned.append(1))
        assert self.press("a", "b", "erase", "space", "symbols", "#", "letters", "q") == "a #q"
        self.press("hide")
        self.press("return")
        assert (len(self.hidden), returned) == (2, [1])

        # the work of the field gives the keyboard to the next one: it stays
        nextField = QtTool.create_text_field(self.window)
        QtTool.set_return_method(self.field, lambda: self.keyboard.set_field(nextField))
        self.press("return")
        assert len(self.hidden) == 2
        assert self.keyboard.show_page("other") == False

    def test_size(self):
        assert self.keyboard.get_keyboard_height(480) == 480 * KEYBOARD_MAXIMUM_HEIGHT
        assert self.keyboard.get_keyboard_height(5000) < 400

        # the keys stay in the keyboard, and never one on another
        areas = [element.get_widget().geometry() for element in self.keyboard.get_elements().values() if element.elementIsVisible]
        assert all(self.keyboard.get_widget().rect().contains(area) for area in areas)
        assert any(first.intersects(second) for number, first in enumerate(areas) for second in areas[number + 1:]) == False

    # the keyboard places its keys itself
    test_maximum_row_height = None
