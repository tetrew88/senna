"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.graphicInput import *
from tests.commons.commonElementTests_s import *

class Test_graphicInput_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the GraphicInput

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                error in the change method
    """

    coreClass = GraphicInput
    values = {"inputText": "Light"}

    def test_error_in_the_change_method(self):
        self.instance.set_change_method(lambda value: 1 / 0)
        assert self.instance.give_change(1) == False
        assert len(self.receivedErrors) == 1
        self.receivedErrors.clear()
