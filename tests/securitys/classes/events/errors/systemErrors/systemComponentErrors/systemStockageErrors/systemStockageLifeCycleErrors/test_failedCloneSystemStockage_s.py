"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedCloneSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneSystemStockage
    target = SystemStockageTarget()
