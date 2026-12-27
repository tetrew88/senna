"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageNotFound
    target = SystemStockageTarget()
