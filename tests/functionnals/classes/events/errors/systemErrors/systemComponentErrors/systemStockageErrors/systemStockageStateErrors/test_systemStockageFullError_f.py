"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageFullError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageFullError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageFullError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageFullError
    target = SystemStockageTarget()
