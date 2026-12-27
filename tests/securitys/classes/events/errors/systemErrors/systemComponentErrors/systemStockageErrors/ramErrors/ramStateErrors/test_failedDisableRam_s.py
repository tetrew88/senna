"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedDisableRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableRam
    target = RamTarget()
