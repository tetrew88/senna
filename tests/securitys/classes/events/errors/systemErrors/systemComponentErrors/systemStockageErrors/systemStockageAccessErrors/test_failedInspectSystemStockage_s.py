"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedInspectSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectSystemStockage
    target = SystemStockageTarget()
