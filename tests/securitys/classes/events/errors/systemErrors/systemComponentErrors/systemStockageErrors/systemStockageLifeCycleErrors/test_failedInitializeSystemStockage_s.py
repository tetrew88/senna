"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedInitializeSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeSystemStockage
    target = SystemStockageTarget()
