"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.ramComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamComparisonError
    target = RamTarget()
