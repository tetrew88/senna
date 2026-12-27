"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageFullError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageFullError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageFullError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageFullError
    target = SystemStockageTarget()
