"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedCreateSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateSystemStockage
    target = SystemStockageTarget()
