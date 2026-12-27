"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedSaveSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveSystemStockage
    target = SystemStockageTarget()
