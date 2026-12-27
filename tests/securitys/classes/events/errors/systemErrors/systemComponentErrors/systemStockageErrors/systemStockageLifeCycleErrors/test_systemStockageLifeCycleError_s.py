"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageLifeCycleError
    target = SystemStockageTarget()
