"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedUnlockRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockRam
    target = RamTarget()
