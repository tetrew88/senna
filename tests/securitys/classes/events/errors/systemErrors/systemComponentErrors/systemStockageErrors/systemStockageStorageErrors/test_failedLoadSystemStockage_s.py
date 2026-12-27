"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedLoadSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadSystemStockage
    target = SystemStockageTarget()
