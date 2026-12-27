"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageInactiveError
    target = SystemStockageTarget()
