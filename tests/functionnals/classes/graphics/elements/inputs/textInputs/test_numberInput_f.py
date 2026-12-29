"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.textInputs.numberInput import *
from tests.commons.commonElementTests_f import *

class Test_numberInput_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the NumberInput

            heritage:
                CommonElementTests_f
    """

    coreClass = NumberInput
    values = {"numberMinimum": -5, "numberMaximum": 50.5}
