"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageReadOnlyError
    target = SystemStockageTarget()
