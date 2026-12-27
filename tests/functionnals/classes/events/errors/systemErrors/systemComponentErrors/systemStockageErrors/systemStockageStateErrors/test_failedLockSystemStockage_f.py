"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedLockSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockSystemStockage
    target = SystemStockageTarget()
