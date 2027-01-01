"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.choiceInput import *
from tests.commons.commonElementTests_f import *

class Test_choiceInput_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the ChoiceInput

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                touch
    """

    coreClass = ChoiceInput
    values = {"choiceValue": 1, "inputChoices": [{"value": 0, "name": "Off"}, {"value": 1, "name": "On"}, {"value": True, "name": "Always"}]}

    def test_scenario_touch(self):
        received = []
        window = QtTool.create_window("test", 500, 200)
        QtTool.show_widget(window)
        self.instance.elementArea = [0, 0, 500, 40]
        self.instance.set_change_method(received.append)
        widget = self.instance.create_widget(window)

        for left, top, width, height in self.instance.get_places(500, 40):
            QTest.mouseClick(widget, Qt.MouseButton.LeftButton, pos=QPoint(round(left + width / 2), round(top + height / 2)))

        assert received == [0, 1, True]

        # between two choices: nothing changes
        left, top, width, height = self.instance.get_places(500, 40)[0]
        self.instance.on_tap((left + width + GRAPHIC_CHOICE_SPACE / 2, 20))
        assert (received, self.instance.choiceValue) == ([0, 1, True], True)
        QtTool.close_widget(window)
