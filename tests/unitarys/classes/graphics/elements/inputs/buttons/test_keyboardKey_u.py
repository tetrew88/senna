"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.keyboardKey import *
from tests.commons.commonElementTests_u import *

class Test_keyboardKey_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the KeyboardKey

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                attributes
                touch
                key which stays pressed
                appearance
    """

    coreClass = KeyboardKey
    values = {"keyName": "a", "inputText": "a"}

    def create_key(self, name: str, **values):
        key = self.coreClass(elementName="key", keyName=name, readOnly=False, **values)
        self.received = []
        self.held = []
        key.set_change_method(self.received.append)
        assert (key.set_hold_method(1), key.set_hold_method(None), key.set_hold_method(self.held.append)) == (False, True, True)
        key.create_widget()
        key.move_widget((0, 0, 60, 50))
        self.addCleanup(key.remove_widget)

        return key

    def test_attributes(self):
        with self.assertRaises(TypeError):
            KeyboardKey(keyName=1)
        with self.assertRaises(TypeError):
            KeyboardKey(readOnly=False).keyName = 1

    def test_touch(self):
        # a letter is given when the finger arrives, only one time
        key = self.create_key("a")
        for gesture in [TOUCH_PRESS, TOUCH_TAP, TOUCH_RELEASE]:
            key.receive_gesture(gesture, (5, 5))
        assert self.received == ["a"]

        # the other ones when it leaves, if it is still on the key
        key = self.create_key("return")
        key.receive_gesture(TOUCH_PRESS, (5, 5))
        assert self.received == []
        key.receive_gesture(TOUCH_RELEASE, (5, 80))
        assert self.received == []
        key.receive_gesture(TOUCH_RELEASE, (5, 5))
        assert self.received == ["return"]

    def test_long_press(self):
        key = self.create_key("a")
        key.receive_gesture(TOUCH_LONG_PRESS, (5, 5))
        assert self.held == ["a"]

        key = self.create_key("erase")
        key.receive_gesture(TOUCH_PRESS, (5, 5))
        key.receive_gesture(TOUCH_LONG_PRESS, (5, 5))
        assert self.wait_for(lambda: len(self.received) >= 3) == True
        key.receive_gesture(TOUCH_RELEASE, (5, 5))
        count = len(self.received)
        QtTool.refresh_application()
        assert (len(self.received), self.held) == (count, [])

    def test_appearance(self):
        for name, values, color in [("a", {"inputText": "a"}, "track"), ("hide", {"buttonPicturePath": GraphicElement.get_icon_path("chevron-down")}, "secondCard"), ("return", {"inputText": "OK", "buttonIsMain": True}, "accent")]:
            key = self.create_key(name, **values)
            assert key.get_background_color() == color
            assert key.get_widget().grab().isNull() == False
            assert key.get_part("icon").elementIsVisible == ("buttonPicturePath" in values)
