"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageExpiredError
    target = SystemStockageTarget()
