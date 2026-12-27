"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.ramLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamLifeCycleError
    target = RamTarget()
