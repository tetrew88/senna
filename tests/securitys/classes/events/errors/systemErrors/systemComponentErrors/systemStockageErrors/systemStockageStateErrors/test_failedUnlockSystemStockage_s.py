"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedUnlockSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockSystemStockage
    target = SystemStockageTarget()
