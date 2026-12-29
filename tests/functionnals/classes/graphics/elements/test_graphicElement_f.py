"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.graphicElement import *
from tests.commons.commonElementTests_f import *

class Test_graphicElement_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicElement

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                thread drawing
    """

    coreClass = GraphicElement
    values = {"elementColumns": 2, "elementRows": 3, "elementIsVisible": True, "elementIsEnabled": True}

    def test_scenario_thread_drawing(self):
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        widget = self.instance.create_widget(window)
        answers = []
        thread = threading.Thread(target=lambda: answers.append(self.instance.redraw()))
        thread.start()
        thread.join()
        assert answers == [True]
        QtTool.close_widget(window)
