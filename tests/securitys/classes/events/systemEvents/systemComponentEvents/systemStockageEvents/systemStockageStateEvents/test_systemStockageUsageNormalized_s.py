"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageUsageNormalized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageUsageNormalized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageUsageNormalized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageUsageNormalized
    target = SystemStockageTarget()
