"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedChangeSystemStockageState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSystemStockageState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSystemStockageState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSystemStockageState
    target = SystemStockageTarget()
