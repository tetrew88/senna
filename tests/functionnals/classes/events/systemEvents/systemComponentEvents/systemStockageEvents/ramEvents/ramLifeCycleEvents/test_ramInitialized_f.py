"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamInitialized
    target = RamTarget()
