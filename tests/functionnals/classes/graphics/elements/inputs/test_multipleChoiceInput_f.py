"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.multipleChoiceInput import *
from tests.commons.commonElementTests_f import *

class Test_multipleChoiceInput_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the MultipleChoiceInput

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                touch
    """

    coreClass = MultipleChoiceInput
    values = {"chosenValues": [1, True], "choiceValue": 1, "inputChoices": [{"value": 0, "name": "Off"}, {"value": 1, "name": "On"}, {"value": True, "name": "Always"}]}

    def test_scenario_touch(self):
        received = []
        window = QtTool.create_window("test", 500, 200)
        QtTool.show_widget(window)
        self.instance.elementArea = [0, 0, 500, 160]
        self.instance.chosenValues = []
        self.instance.set_change_method(received.append)
        widget = self.instance.create_widget(window)

        # the last line, the first one, then the last one again
        for number in [2, 0, 2]:
            left, top, width, height = self.instance.get_places(500, 160)[number]
            QTest.mouseClick(widget, Qt.MouseButton.LeftButton, pos=QPoint(round(left + width / 2), round(top + height / 2)))

        assert received == [[True], [0, True], [0]]
        QtTool.close_widget(window)
