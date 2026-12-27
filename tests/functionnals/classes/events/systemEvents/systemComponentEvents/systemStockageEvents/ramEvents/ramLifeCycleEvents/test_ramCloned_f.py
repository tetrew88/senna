"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamCloned
    target = RamTarget()
