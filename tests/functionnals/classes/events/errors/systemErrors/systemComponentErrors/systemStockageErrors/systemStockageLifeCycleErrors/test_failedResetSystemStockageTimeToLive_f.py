"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedResetSystemStockageTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetSystemStockageTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetSystemStockageTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetSystemStockageTimeToLive
    target = SystemStockageTarget()
