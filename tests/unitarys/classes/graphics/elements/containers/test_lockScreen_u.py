"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.lockScreen import *
from tests.commons.commonElementTests_u import *

class Test_lockScreen_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the LockScreen

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                attributes
                methods
                message
                password
                blurred picture
                pin
    """

    coreClass = LockScreen
    values = {"lockUserName": "tetrew", "lockMessage": "locked", "lockTexts": {"password": "Password", "pin": "Pin", "unlock": "Unlock", "leave": "Leave", "usePassword": "Use password", "usePin": "Use pin"}, "lockHasPin": False}

    def setUp(self):
        CommonElementTests_u.setUp(self)
        self.received = []
        self.screen = self.coreClass(elementName="screen", readOnly=False, **self.values)
        self.screen.create_widget()
        self.screen.move_widget((0, 0, 800, 500))
        self.screen.place_elements()

    def test_attributes(self):
        for name, value in [("lockUserName", 1), ("lockMessage", 1), ("lockTexts", {"unlock": 1}), ("lockTexts", "a")]:
            with self.assertRaises(TypeError):
                LockScreen(**{name: value})
            with self.assertRaises(TypeError):
                setattr(self.screen, name, value)

    def test_methods(self):
        assert self.screen.set_lock_methods(1) == self.screen.set_lock_methods(None, 1) == False
        assert self.screen.set_lock_methods(self.received.append, lambda: self.received.append("leave")) == True
        # an empty field is not an error
        self.screen.ask_unlock()
        assert self.received == []
        self.screen.get_element("lockPassword").receive_text("secret")
        self.screen.get_element("lockUnlock").receive_gesture(TOUCH_TAP, (1, 1))
        self.screen.get_element("lockLeave").receive_gesture(TOUCH_TAP, (1, 1))
        assert self.wait_for(lambda: len(self.received) == 2) == True
        assert self.received == ["secret", "leave"]
        assert self.screen.get_element("lockPassword").get_input() == ""

        # the key Enter does the same work
        self.screen.get_element("lockPassword").receive_text("other")
        self.screen.get_element("lockPassword").receive_return()
        assert self.received[-1] == "other"

    def test_message(self):
        assert self.screen.show_message("refused") == True
        assert self.screen.get_element("lockMessage").displayText == self.screen.lockMessage == "refused"
        assert self.screen.show_message(1) == False
        assert LockScreen(readOnly=False).show_message("a") == True
        self.screen.lock()
        assert self.screen.show_message("b") == False

    def test_blurred_picture(self):
        assert self.screen.set_blurred_widget(None) == False
        window = QtTool.create_window("test", 200, 100)
        assert self.screen.set_blurred_widget(window) == True
        image = self.screen.get_widget().grab()
        assert image.isNull() == False
        QtTool.close_widget(window)

    # the card has its own place, in the center
    test_maximum_row_height = None

    def test_pin(self):
        with self.assertRaises(TypeError):
            LockScreen(lockHasPin=1)
        with self.assertRaises(TypeError):
            self.screen.lockHasPin = 1

        self.screen.set_lock_methods(None, None, self.received.append)
        assert (self.screen.show_pin(1), self.screen.get_element("lockPin"), self.screen.show_pin(), self.screen.lockHasPin) == (False, None, True, True)
        assert self.screen.get_element("lockPassword") is None

        for key in ["1", "2", "3", "4", "return"]:
            self.screen.get_element("lockPin").press_key(key)

        assert self.received == ["1234"]
        # the two fields replace each other
        for name, field in [("lockUsePassword", "lockPassword"), ("lockUsePin", "lockPin")]:
            self.screen.get_element(name).receive_gesture(TOUCH_TAP, (1, 1))
            assert self.wait_for(lambda: self.screen.get_element(field) is not None) == True

        assert self.screen.remove_pin() == True
        assert (self.screen.lockHasPin, self.screen.get_element("lockUsePin"), self.screen.get_element("lockPin")) == (False, None, None)
        self.screen.lock()
        assert self.screen.show_pin() == self.screen.remove_pin() == False
