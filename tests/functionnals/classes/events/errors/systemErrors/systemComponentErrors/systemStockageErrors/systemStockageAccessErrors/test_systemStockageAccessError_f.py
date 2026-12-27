"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageAccessError
    target = SystemStockageTarget()
