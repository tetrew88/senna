"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageLifeCycleError
    target = SystemStockageTarget()
