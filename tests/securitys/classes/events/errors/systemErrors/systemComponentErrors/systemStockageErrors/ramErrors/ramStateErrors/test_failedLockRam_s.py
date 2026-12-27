"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedLockRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockRam
    target = RamTarget()
