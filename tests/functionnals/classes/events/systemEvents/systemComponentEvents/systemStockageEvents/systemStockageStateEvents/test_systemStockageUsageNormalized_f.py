"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageUsageNormalized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageUsageNormalized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageUsageNormalized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageUsageNormalized
    target = SystemStockageTarget()
