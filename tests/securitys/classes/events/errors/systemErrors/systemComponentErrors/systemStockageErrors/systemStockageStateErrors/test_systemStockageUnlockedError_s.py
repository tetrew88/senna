"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageUnlockedError
    target = SystemStockageTarget()
