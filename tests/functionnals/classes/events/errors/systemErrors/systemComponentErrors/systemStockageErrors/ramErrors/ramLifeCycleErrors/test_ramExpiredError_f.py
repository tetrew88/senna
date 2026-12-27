"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.ramExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamExpiredError
    target = RamTarget()
