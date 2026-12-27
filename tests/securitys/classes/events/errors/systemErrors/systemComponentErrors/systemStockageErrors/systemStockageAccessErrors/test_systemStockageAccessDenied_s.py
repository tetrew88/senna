"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageAccessDenied
    target = SystemStockageTarget()
