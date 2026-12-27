"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.ramLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamLifeCycleError
    target = RamTarget()
