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
                change method
    """

    coreClass = GraphicInput
    values = {"inputText": "Light"}
    badValues = {"inputText": [1, None]}

    def test_change_method(self):
        received = []
        assert self.instance.set_change_method("print") == False
        assert self.instance.give_change(1) == True
        assert self.instance.set_change_method(received.append) == True
        assert self.instance.give_change(2) == True
        assert self.instance.set_change_method(None) == True
        self.instance.give_change(3)
        assert received == [2]
