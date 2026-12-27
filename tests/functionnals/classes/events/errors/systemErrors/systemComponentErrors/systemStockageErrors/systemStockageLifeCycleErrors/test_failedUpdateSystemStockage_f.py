"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemStockage
    target = SystemStockageTarget()
