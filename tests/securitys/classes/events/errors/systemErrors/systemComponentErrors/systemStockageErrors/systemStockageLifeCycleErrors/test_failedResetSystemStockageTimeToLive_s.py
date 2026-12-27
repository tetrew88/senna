"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedResetSystemStockageTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetSystemStockageTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetSystemStockageTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetSystemStockageTimeToLive
    target = SystemStockageTarget()
