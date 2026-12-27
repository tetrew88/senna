"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.ramExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamExpiredError
    target = RamTarget()
