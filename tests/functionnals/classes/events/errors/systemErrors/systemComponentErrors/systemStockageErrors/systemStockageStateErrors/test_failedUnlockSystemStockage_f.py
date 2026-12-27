"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedUnlockSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockSystemStockage
    target = SystemStockageTarget()
