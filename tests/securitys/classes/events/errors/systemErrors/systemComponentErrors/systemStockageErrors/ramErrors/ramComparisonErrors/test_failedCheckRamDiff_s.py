"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.failedCheckRamDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckRamDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckRamDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckRamDiff
    target = RamTarget()
