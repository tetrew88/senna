"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageInspected
    target = SystemStockageTarget()
