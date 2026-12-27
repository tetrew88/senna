"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.failedCheckRamEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckRamEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckRamEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckRamEquality
    target = RamTarget()
