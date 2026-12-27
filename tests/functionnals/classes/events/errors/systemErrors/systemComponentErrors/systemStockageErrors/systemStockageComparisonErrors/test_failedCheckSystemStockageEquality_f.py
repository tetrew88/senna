"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.failedCheckSystemStockageEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemStockageEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemStockageEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemStockageEquality
    target = SystemStockageTarget()
