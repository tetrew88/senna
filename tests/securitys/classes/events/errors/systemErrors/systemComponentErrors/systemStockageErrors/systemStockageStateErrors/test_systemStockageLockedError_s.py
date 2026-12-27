"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageLockedError
    target = SystemStockageTarget()
