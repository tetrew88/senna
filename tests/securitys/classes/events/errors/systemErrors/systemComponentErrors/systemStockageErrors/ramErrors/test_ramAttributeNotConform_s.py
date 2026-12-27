"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamAttributeNotConform
    target = RamTarget()
