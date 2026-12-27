"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedUpdateRamTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRamTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRamTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRamTimeToLive
    target = RamTarget()
