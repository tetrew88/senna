"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedInspectSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectSystemStockage
    target = SystemStockageTarget()
