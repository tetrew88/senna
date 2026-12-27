"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedDisableSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableSystemStockage
    target = SystemStockageTarget()
