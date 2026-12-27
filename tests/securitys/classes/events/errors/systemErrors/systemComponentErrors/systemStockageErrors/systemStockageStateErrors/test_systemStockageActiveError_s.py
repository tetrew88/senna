"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageActiveError
    target = SystemStockageTarget()
