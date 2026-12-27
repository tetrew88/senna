"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockageTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemStockageTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemStockageTimeToLive
    target = SystemStockageTarget()
