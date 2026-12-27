"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.failedCheckRamEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckRamEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckRamEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckRamEquality
    target = RamTarget()
