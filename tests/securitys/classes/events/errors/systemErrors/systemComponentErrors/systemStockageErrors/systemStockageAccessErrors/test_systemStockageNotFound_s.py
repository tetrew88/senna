"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageNotFound
    target = SystemStockageTarget()
