"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.button import *
from tests.commons.commonElementTests_f import *

class Test_button_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the Button

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                touch
                replaced part
    """

    coreClass = Button
    values = {"buttonIsMain": True}

    def test_scenario_touch(self):
        received = []
        self.instance.set_change_method(received.append)
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        widget = self.instance.create_widget(window)
        QTest.mouseClick(widget, Qt.MouseButton.LeftButton)
        assert received == ["tested"]
        self.instance.elementIsEnabled = False
        QTest.mouseClick(widget, Qt.MouseButton.LeftButton)
        assert received == ["tested"]
        QtTool.close_widget(window)

    def test_scenario_replaced_part(self):
        from classes.graphics.elements.parts.backgroundPart import BackgroundPart as SennaBackgroundPart

        class BackgroundPart(SennaBackgroundPart):
            def draw_part(self, painter):
                QtTool.draw_rectangle(painter, self.elementArea, "#00ff00")

        assert GraphicElement.get_class_registry().register_class(BackgroundPart, replaceClass=True) == True
        assert self.get_picture(self.create()).pixelColor(5, 5).name() == "#00ff00"
