"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedRegisterRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterRam
    target = RamTarget()
