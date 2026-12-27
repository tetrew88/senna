"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.ramComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamComparisonError
    target = RamTarget()
