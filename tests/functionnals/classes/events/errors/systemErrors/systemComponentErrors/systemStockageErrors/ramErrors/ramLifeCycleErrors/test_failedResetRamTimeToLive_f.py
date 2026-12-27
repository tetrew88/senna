"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedResetRamTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetRamTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetRamTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetRamTimeToLive
    target = RamTarget()
