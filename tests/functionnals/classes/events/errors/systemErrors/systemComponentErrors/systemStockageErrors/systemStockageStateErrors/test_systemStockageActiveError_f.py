"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageActiveError
    target = SystemStockageTarget()
