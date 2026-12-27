"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageLockedError
    target = SystemStockageTarget()
