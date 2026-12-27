"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.failedCheckSystemStockageDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemStockageDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemStockageDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemStockageDiff
    target = SystemStockageTarget()
