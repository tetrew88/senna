"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageInactiveError
    target = SystemStockageTarget()
