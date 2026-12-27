"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.failedCheckRamDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckRamDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckRamDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckRamDiff
    target = RamTarget()
