"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedRegisterSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterSystemStockage
    target = SystemStockageTarget()
