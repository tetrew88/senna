"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.failedCheckSystemStockageEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemStockageEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemStockageEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemStockageEquality
    target = SystemStockageTarget()
