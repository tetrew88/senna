"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockageTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemStockageTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemStockageTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemStockageTimeToLive
    target = SystemStockageTarget()
