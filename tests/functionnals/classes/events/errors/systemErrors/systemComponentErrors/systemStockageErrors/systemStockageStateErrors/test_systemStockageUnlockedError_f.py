"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageUnlockedError
    target = SystemStockageTarget()
