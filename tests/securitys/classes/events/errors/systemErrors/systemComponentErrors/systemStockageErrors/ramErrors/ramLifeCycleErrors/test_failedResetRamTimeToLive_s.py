"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedResetRamTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetRamTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetRamTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetRamTimeToLive
    target = RamTarget()
