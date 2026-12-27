"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageAccessDenied
    target = SystemStockageTarget()
