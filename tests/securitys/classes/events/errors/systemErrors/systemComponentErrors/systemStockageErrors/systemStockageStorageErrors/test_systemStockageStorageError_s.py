"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.systemStockageStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageStorageError
    target = SystemStockageTarget()
