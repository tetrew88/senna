"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.ramStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamStorageError
    target = RamTarget()
