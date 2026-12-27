"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageAlmostFull import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageAlmostFull_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageAlmostFull

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageAlmostFull
    target = SystemStockageTarget()
