"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedLockSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockSystemStockage
    target = SystemStockageTarget()
