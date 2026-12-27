"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedCheckRamChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckRamChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckRamChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckRamChecksum
    target = RamTarget()
