"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.ramStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamStorageError
    target = RamTarget()
