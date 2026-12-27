"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedActivateRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateRam
    target = RamTarget()
