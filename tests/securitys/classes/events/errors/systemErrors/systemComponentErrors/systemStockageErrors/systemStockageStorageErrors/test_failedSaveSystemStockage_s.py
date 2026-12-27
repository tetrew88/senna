"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedSaveSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveSystemStockage
    target = SystemStockageTarget()
