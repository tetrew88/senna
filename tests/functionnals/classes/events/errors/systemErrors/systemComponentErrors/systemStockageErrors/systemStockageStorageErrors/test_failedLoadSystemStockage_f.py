"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedLoadSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadSystemStockage
    target = SystemStockageTarget()
