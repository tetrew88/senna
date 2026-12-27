"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedCheckSystemStockageConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemStockageConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemStockageConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemStockageConformity
    target = SystemStockageTarget()
