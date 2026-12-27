"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageStateError
    target = SystemStockageTarget()
