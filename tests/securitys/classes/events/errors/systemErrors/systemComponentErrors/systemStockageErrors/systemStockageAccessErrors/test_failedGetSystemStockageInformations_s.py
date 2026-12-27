"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedGetSystemStockageInformations import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSystemStockageInformations_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSystemStockageInformations

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSystemStockageInformations
    target = SystemStockageTarget()
