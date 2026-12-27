"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageStateError
    target = SystemStockageTarget()
