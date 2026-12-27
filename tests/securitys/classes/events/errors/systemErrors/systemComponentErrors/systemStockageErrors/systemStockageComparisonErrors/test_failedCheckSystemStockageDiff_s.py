"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.failedCheckSystemStockageDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemStockageDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemStockageDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemStockageDiff
    target = SystemStockageTarget()
