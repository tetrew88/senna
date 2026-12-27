"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedChangeSystemStockageState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSystemStockageState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemStockageState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSystemStockageState
    target = SystemStockageTarget()
