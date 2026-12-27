"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedUnregisterSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterSystemStockage
    target = SystemStockageTarget()
