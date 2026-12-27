"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageReadOnlyError
    target = SystemStockageTarget()
