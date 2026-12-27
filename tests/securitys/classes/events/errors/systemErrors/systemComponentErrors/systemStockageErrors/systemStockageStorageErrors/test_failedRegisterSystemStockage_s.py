"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedRegisterSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterSystemStockage
    target = SystemStockageTarget()
