"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedUnregisterSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterSystemStockage
    target = SystemStockageTarget()
