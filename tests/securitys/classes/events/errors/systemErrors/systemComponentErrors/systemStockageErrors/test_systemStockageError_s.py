"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageError
    target = SystemStockageTarget()
