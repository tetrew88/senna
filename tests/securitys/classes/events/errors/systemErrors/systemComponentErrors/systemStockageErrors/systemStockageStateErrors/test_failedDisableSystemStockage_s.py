"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedDisableSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableSystemStockage
    target = SystemStockageTarget()
