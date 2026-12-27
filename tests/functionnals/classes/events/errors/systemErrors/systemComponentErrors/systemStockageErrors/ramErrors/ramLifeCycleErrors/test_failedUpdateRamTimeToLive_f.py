"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedUpdateRamTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRamTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRamTimeToLive
    target = RamTarget()
