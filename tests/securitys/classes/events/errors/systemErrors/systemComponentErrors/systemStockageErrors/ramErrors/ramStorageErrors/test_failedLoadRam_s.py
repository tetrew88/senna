"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedLoadRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadRam
    target = RamTarget()
