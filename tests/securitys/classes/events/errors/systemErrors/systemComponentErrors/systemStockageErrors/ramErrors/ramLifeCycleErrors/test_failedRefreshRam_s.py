"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedRefreshRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRefreshRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRefreshRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRefreshRam
    target = RamTarget()
