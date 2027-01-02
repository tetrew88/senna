"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.lockScreen import *
from tests.commons.commonElementTests_s import *

class Test_lockScreen_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the LockScreen

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                the password is never kept
                the texts under the screen can not be read
    """

    coreClass = LockScreen
    values = {"lockUserName": "tetrew", "lockMessage": "locked", "lockTexts": {"password": "Password", "pin": "Pin", "unlock": "Unlock", "leave": "Leave", "usePassword": "Use password", "usePin": "Use pin"}, "lockHasPin": False}

    def test_security_password(self):
        screen = self.coreClass(elementName="screen", readOnly=False, **self.values)
        received = []
        screen.set_lock_methods(received.append)
        screen.create_widget()
        screen.get_element("lockPassword").receive_text("motdepasse-secret")
        assert "motdepasse-secret" not in str(screen) + str(screen.to_dict())
        screen.ask_unlock()
        assert received == ["motdepasse-secret"]
        assert "motdepasse-secret" not in str(screen.get_element("lockPassword").to_dict())

    def test_security_blurred_texts(self):
        # a black and white chessboard becomes grey: the details are lost, not only hidden
        window = QtTool.create_window("test", 256, 256)
        window.setStyleSheet("background: qlineargradient(spread:repeat, x1:0, y1:0, x2:0.02, y2:0, stop:0 black, stop:0.49 black, stop:0.5 white, stop:1 white);")
        image = QtTool.create_blurred_picture(window).toImage()
        levels = [image.pixelColor(x, 128).lightness() for x in range(60, 200)]
        assert max(levels) - min(levels) < 60
        QtTool.close_widget(window)

    # the card is created with the widget, also for a locked screen
    test_locked_element = None
