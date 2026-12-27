"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedRefreshSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRefreshSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRefreshSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRefreshSystemStockage
    target = SystemStockageTarget()
