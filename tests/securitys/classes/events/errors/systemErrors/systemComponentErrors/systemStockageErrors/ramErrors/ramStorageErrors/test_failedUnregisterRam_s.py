"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedUnregisterRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterRam
    target = RamTarget()
