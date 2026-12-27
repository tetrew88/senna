"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.systemStockageComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageComparisonError
    target = SystemStockageTarget()
