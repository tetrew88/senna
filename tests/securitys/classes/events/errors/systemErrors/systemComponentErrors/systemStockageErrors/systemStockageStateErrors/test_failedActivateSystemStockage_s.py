"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedActivateSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateSystemStockage
    target = SystemStockageTarget()
