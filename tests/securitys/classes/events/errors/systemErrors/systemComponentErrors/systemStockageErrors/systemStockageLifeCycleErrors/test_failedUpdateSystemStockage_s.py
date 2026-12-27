"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemStockage
    target = SystemStockageTarget()
