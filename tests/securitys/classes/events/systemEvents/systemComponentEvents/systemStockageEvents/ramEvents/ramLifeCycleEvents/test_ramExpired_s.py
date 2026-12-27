"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamExpired
    target = RamTarget()
