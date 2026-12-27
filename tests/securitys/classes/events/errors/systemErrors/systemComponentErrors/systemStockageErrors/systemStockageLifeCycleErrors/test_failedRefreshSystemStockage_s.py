"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedRefreshSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRefreshSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRefreshSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRefreshSystemStockage
    target = SystemStockageTarget()
