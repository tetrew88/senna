"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.textInputs.numberInput import *
from tests.commons.commonElementTests_s import *

class Test_numberInput_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the NumberInput

            heritage:
                CommonElementTests_s
    """

    coreClass = NumberInput
    values = {"numberMinimum": -5, "numberMaximum": 50.5}
