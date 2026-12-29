"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.graphicInput import *
from tests.commons.commonElementTests_u import *

class Test_graphicInput_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the GraphicInput

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                receive touch of another program
                change method
    """

    coreClass = GraphicInput
    values = {"inputText": "Light"}
    badValues = {"inputText": [1, None]}

    def test_receive_touch_of_another_program(self):
        received = []
        element = GraphicInput(elementName="input", readOnly=False)
        element.set_change_method(received.append)
        assert element.receive_change("anything") == True
        assert (element.get_change_value(), received) == ("input", ["input"])

    def test_change_method(self):
        received = []
        assert self.instance.set_change_method("print") == False
        assert self.instance.give_change(1) == True
        assert self.instance.set_change_method(received.append) == True
        assert self.instance.give_change(2) == True
        assert self.instance.set_change_method(None) == True
        self.instance.give_change(3)
        assert received == [2]
