"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamAttributeNotConform
    target = RamTarget()
