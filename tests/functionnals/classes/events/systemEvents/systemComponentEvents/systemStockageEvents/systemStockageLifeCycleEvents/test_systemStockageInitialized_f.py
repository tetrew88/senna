"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageInitialized
    target = SystemStockageTarget()
