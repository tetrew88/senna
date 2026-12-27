"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageExpiredError
    target = SystemStockageTarget()
