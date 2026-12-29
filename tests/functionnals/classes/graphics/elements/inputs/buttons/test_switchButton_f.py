"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.switchButton import *
from tests.commons.commonElementTests_f import *

class Test_switchButton_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the SwitchButton

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                touch
    """

    coreClass = SwitchButton
    values = {"switchIsOn": True}

    def test_scenario_touch(self):
        received = []
        self.instance.set_change_method(received.append)
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        widget = self.instance.create_widget(window)
        QTest.mouseClick(widget, Qt.MouseButton.LeftButton)
        QTest.mouseClick(widget, Qt.MouseButton.LeftButton)
        assert received == [False, True]
        assert self.instance.switchIsOn == True
        QtTool.close_widget(window)
