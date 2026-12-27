"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.systemStockageStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageStorageError
    target = SystemStockageTarget()
